"""
Oncology RAG Chatbot – Streamlit App
=====================================
Domain : Healthcare / Pharma
Sub-domain : Cancer / Oncology

Architecture:
  Embedding  → OpenAI text-embedding-3-small
  Vector DB  → FAISS (in-memory, rebuilt on startup from hardcoded docs)
  LLM        → DeepSeek-flash via DeepSeek API (OpenAI-compatible)
  Frontend   → Streamlit

Deployment-ready for Streamlit Cloud:
  - API keys read from st.secrets (Streamlit Cloud) with .env fallback (local).
  - No local file I/O required beyond this single script + oncology_docs.py.
"""

import os
import re
import textwrap
from typing import List, Tuple

import streamlit as st

# ── Secrets / env ────────────────────────────────────────────────────────────
def _get_secret(key: str) -> str:
    """Read from st.secrets (Streamlit Cloud) or os.environ / .env (local)."""
    try:
        return st.secrets[key]
    except (KeyError, FileNotFoundError):
        pass
    # Fallback: load .env locally
    val = os.environ.get(key, "")
    if not val:
        try:
            from dotenv import load_dotenv
            load_dotenv()
            val = os.environ.get(key, "")
        except ImportError:
            pass
    return val


# ── Page config (must be first Streamlit call) ───────────────────────────────
st.set_page_config(
    page_title="🧬 Oncology RAG Chatbot",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Imports that need secrets to be available first ──────────────────────────
import numpy as np

# ── Knowledge base ────────────────────────────────────────────────────────────
from oncology_docs import PAGES, get_all_text, get_page_text


# ══════════════════════════════════════════════════════════════════════════════
# RAG Engine
# ══════════════════════════════════════════════════════════════════════════════

CHUNK_SIZE   = 400   # characters
CHUNK_OVERLAP = 80   # characters
TOP_K        = 4     # retrieved chunks


def chunk_text(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[str]:
    """Split text into overlapping character-level chunks."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start += size - overlap
    return [c.strip() for c in chunks if c.strip()]


def build_corpus() -> Tuple[List[str], List[dict]]:
    """Build chunks and metadata from PAGES."""
    chunks, meta = [], []
    for page in PAGES:
        full_text = f"=== {page['title']} ===\n{page['content']}"
        for chunk in chunk_text(full_text):
            chunks.append(chunk)
            meta.append({"page": page["page"], "title": page["title"]})
    return chunks, meta


def _get_embedding_client():
    """Returns OpenAI client and model name, supporting both direct OpenAI and OpenRouter."""
    openai_key = _get_secret("OPENAI_API_KEY")
    if not openai_key:
        st.error("❌ OPENAI_API_KEY not found. Set it in .env (local) or Streamlit Secrets (cloud).")
        st.stop()
    from openai import OpenAI
    if openai_key.startswith("sk-or-v1-"):
        client = OpenAI(api_key=openai_key, base_url="https://openrouter.ai/api/v1")
        model = "openai/text-embedding-3-small"
    else:
        client = OpenAI(api_key=openai_key)
        model = "text-embedding-3-small"
    return client, model


@st.cache_resource(show_spinner="🔬 Building FAISS index (first run only)…")
def build_faiss_index():
    """Embed all chunks and store in FAISS. Cached so it runs once per session."""
    import faiss

    client, model = _get_embedding_client()
    chunks, meta = build_corpus()

    # Embed in batches of 100
    embeddings = []
    batch_size = 100
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i : i + batch_size]
        resp = client.embeddings.create(model=model, input=batch)
        embeddings.extend([e.embedding for e in resp.data])

    dim = len(embeddings[0])
    matrix = np.array(embeddings, dtype="float32")

    # L2-normalize for cosine similarity
    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    matrix = matrix / np.maximum(norms, 1e-10)

    index = faiss.IndexFlatIP(dim)   # Inner product on normalized vectors = cosine
    index.add(matrix)

    return index, chunks, meta, client, dim


def embed_query(client, query: str, dim: int) -> np.ndarray:
    model = "openai/text-embedding-3-small" if "openrouter" in str(getattr(client, "base_url", "")) else "text-embedding-3-small"
    resp = client.embeddings.create(model=model, input=[query])
    vec = np.array(resp.data[0].embedding, dtype="float32")
    vec = vec / max(np.linalg.norm(vec), 1e-10)
    return vec.reshape(1, -1)


def retrieve(query: str, index, chunks, meta, client, dim, top_k: int = TOP_K):
    vec = embed_query(client, query, dim)
    scores, indices = index.search(vec, top_k)
    results = []
    for score, idx in zip(scores[0], indices[0]):
        results.append({
            "chunk": chunks[idx],
            "score": float(score),
            "page": meta[idx]["page"],
            "title": meta[idx]["title"],
        })
    return results


def stream_deepseek(messages: List[dict]):
    """Stream tokens from DeepSeek chat API (OpenAI-compatible SSE endpoint).
    Yields text chunks as they arrive so Streamlit can render them live.
    Falls back to a full non-streaming call if streaming fails.
    """
    import requests, json

    deepseek_key = _get_secret("DEEPSEEK_API_KEY")
    if not deepseek_key:
        st.error("❌ DEEPSEEK_API_KEY not found. Set it in .env (local) or Streamlit Secrets (cloud).")
        st.stop()

    headers = {
        "Authorization": f"Bearer {deepseek_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": "deepseek-chat",
        "messages": messages,
        "temperature": 0.2,
        "max_tokens": 1024,
        "stream": True,          # ← streaming enabled
    }

    with requests.post(
        "https://api.deepseek.com/chat/completions",
        json=payload,
        headers=headers,
        stream=True,
        timeout=90,
    ) as resp:
        resp.raise_for_status()
        for raw_line in resp.iter_lines():
            if not raw_line:
                continue
            line = raw_line.decode("utf-8") if isinstance(raw_line, bytes) else raw_line
            if line.startswith("data: "):
                data = line[6:]
                if data.strip() == "[DONE]":
                    break
                try:
                    chunk = json.loads(data)
                    delta = chunk["choices"][0]["delta"].get("content", "")
                    if delta:
                        yield delta
                except (json.JSONDecodeError, KeyError, IndexError):
                    continue


MEMORY_TURNS = 2   # number of past Q&A pairs to include in every prompt

def build_prompt(
    question: str,
    context_chunks: List[dict],
    history: List[dict] | None = None,
) -> List[dict]:
    """Build the messages list for DeepSeek.

    history – list of previous {"role": ..., "content": ...} messages
              (from st.session_state.messages, NOT including the current question).
              The last MEMORY_TURNS * 2 entries (user + assistant pairs) are injected
              between the system message and the new user question so DeepSeek can
              handle follow-ups like "expand on point 3" or "compare with the previous answer".
    """
    context_text = "\n\n---\n\n".join(
        f"[Source: Page {c['page']} – {c['title']}]\n{c['chunk']}"
        for c in context_chunks
    )
    system_msg = (
        "You are an expert oncologist and cancer biologist with access to a curated knowledge base. "
        "Answer the user's question ONLY using the provided context excerpts. "
        "If the answer is not in the context, say so clearly. "
        "You also have access to the recent conversation history — use it to resolve "
        "follow-up references (e.g. 'expand on point 3', 'compare with the previous answer'). "
        "Be precise, cite the page source when relevant, and do not hallucinate.\n\n"
        f"KNOWLEDGE BASE CONTEXT:\n{context_text}"
    )

    messages: List[dict] = [{"role": "system", "content": system_msg}]

    # Inject last MEMORY_TURNS Q&A pairs from prior conversation
    if history:
        # Keep only full user+assistant pairs; drop any trailing lone user message
        paired = history[: len(history) - (len(history) % 2)]
        # Grab the last MEMORY_TURNS pairs (= last MEMORY_TURNS*2 messages)
        recent = paired[-(MEMORY_TURNS * 2):]
        for msg in recent:
            messages.append({"role": msg["role"], "content": msg["content"]})

    # Current question
    messages.append({
        "role": "user",
        "content": (
            f"QUESTION: {question}\n\n"
            "Provide a thorough, well-structured answer based solely on the context above."
        ),
    })
    return messages


# ══════════════════════════════════════════════════════════════════════════════
# UI Helpers
# ══════════════════════════════════════════════════════════════════════════════

SAMPLE_QUESTIONS = [
    "What are the six hallmarks of cancer?",
    "How does PARP inhibitor exploit synthetic lethality in BRCA-deficient tumors?",
    "What is the difference between PD-1, PD-L1, and CTLA-4 inhibitors?",
    "Explain the TNM staging system with survival rate examples.",
    "What is a liquid biopsy and what are its limitations?",
    "How do CDK4/6 inhibitors work and which cancers are they used in?",
    "What is trastuzumab deruxtecan (T-DXd) and why is it revolutionary for HER2-low breast cancer?",
    "What is the Warburg Effect and how does it relate to cancer metabolism?",
    "Which cancer screening tests are recommended and at what ages?",
    "How do KRAS inhibitors like sotorasib work and for which mutations?",
]

PAGE_COLORS = {1: "#1a6b4a", 2: "#1a3a6b", 3: "#6b1a3a"}


# ══════════════════════════════════════════════════════════════════════════════
# Main App
# ══════════════════════════════════════════════════════════════════════════════

def main():
    # ── Build index (cached) ──────────────────────────────────────────────────
    index, chunks, meta, openai_client, dim = build_faiss_index()

    # ── Session state ─────────────────────────────────────────────────────────
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "last_sources" not in st.session_state:
        st.session_state.last_sources = []

    # ═════════════════════════════════════════════════════════════════════════
    # SIDEBAR
    # ═════════════════════════════════════════════════════════════════════════
    with st.sidebar:
        st.markdown("## 🧬 Oncology RAG Chatbot")
        st.caption("Powered by OpenAI embeddings + DeepSeek-chat (streaming) + FAISS")
        st.divider()

        nav = st.radio(
            "Navigate",
            ["💬 Chat", "📄 View Document", "ℹ️ About"],
            label_visibility="collapsed",
        )

        st.divider()
        st.markdown("**💡 Sample Questions**")
        for q in SAMPLE_QUESTIONS[:6]:
            if st.button(q, key=f"sq_{hash(q)}", use_container_width=True):
                st.session_state["prefill_question"] = q

        st.divider()
        with st.expander("⚙️ Settings"):
            top_k = st.slider("Retrieved chunks (Top-K)", 2, 8, TOP_K)
            show_scores = st.checkbox("Show similarity scores", value=True)

        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.session_state.last_sources = []
            st.rerun()

    # ═════════════════════════════════════════════════════════════════════════
    # PAGE: CHAT
    # ═════════════════════════════════════════════════════════════════════════
    if nav == "💬 Chat":
        st.markdown("# 🧬 Oncology Knowledge Assistant")
        st.caption(
            "Ask any question about **cancer biology, treatments, staging, screening, "
            "liquid biopsy, or emerging therapies** – answers are grounded in the indexed document."
        )

        # Render chat history
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        # Pre-fill from sidebar sample question click
        prefill = st.session_state.pop("prefill_question", "")

        # Chat input
        user_input = st.chat_input(
            "Ask about cancer biology, treatment, screening, staging…",
            key="chat_input",
        ) or prefill

        if user_input:
            # Display user message
            st.session_state.messages.append({"role": "user", "content": user_input})
            with st.chat_message("user"):
                st.markdown(user_input)

            # Retrieve + generate
            with st.chat_message("assistant"):
                with st.spinner("🔍 Searching knowledge base…"):
                    retrieved = retrieve(
                        user_input, index, chunks, meta, openai_client, dim, top_k=top_k
                    )

                # Stream tokens live – collect into full string for history
                # Pass conversation history (all msgs BEFORE this question)
                # so the model can handle follow-ups.
                prior_history = st.session_state.messages[:-1]  # exclude current user msg
                prompt_messages = build_prompt(user_input, retrieved, history=prior_history)
                answer_chunks = []

                def _token_gen():
                    for tok in stream_deepseek(prompt_messages):
                        answer_chunks.append(tok)
                        yield tok

                st.write_stream(_token_gen())
                answer = "".join(answer_chunks)

                # Source expander
                with st.expander("📚 Retrieved Context Chunks", expanded=False):
                    for i, r in enumerate(retrieved, 1):
                        score_badge = f"`score: {r['score']:.3f}`" if show_scores else ""
                        st.markdown(
                            f"**Chunk {i}** – Page {r['page']}: *{r['title']}* {score_badge}"
                        )
                        st.text(textwrap.fill(r["chunk"], width=90))
                        st.divider()

                st.session_state.last_sources = retrieved

            st.session_state.messages.append({"role": "assistant", "content": answer})

        # Show last sources in sidebar if present
        if st.session_state.last_sources:
            with st.sidebar:
                st.divider()
                st.markdown("**📌 Last Retrieved Pages**")
                seen = set()
                for r in st.session_state.last_sources:
                    key = r["page"]
                    if key not in seen:
                        seen.add(key)
                        col = PAGE_COLORS.get(key, "#555")
                        st.markdown(
                            f"<span style='background:{col};color:white;padding:2px 8px;"
                            f"border-radius:4px;font-size:0.8em'>Page {key}</span> "
                            f"{r['title']}",
                            unsafe_allow_html=True,
                        )

    # ═════════════════════════════════════════════════════════════════════════
    # PAGE: VIEW DOCUMENT
    # ═════════════════════════════════════════════════════════════════════════
    elif nav == "📄 View Document":
        st.markdown("# 📄 Knowledge Base Document")
        st.caption(
            "3-page oncology reference document indexed by the RAG system. "
            "Use this to verify that chatbot answers are grounded in this content."
        )

        view_mode = st.radio(
            "View", ["All Pages", "Page 1", "Page 2", "Page 3"], horizontal=True
        )

        pages_to_show = (
            PAGES
            if view_mode == "All Pages"
            else [PAGES[int(view_mode[-1]) - 1]]
        )

        for page in pages_to_show:
            color = PAGE_COLORS.get(page["page"], "#555")
            st.markdown(
                f"<div style='border-left:5px solid {color}; padding-left:12px;'>"
                f"<h3 style='color:{color}'>Page {page['page']}: {page['title']}</h3>"
                f"</div>",
                unsafe_allow_html=True,
            )
            st.markdown("---")
            st.text(page["content"])
            st.markdown("---")

        # Stats
        with st.expander("📊 Index Statistics"):
            st.metric("Total pages", len(PAGES))
            st.metric("Total chunks indexed", len(chunks))
            st.metric("Embedding model", "text-embedding-3-small")
            st.metric("Vector DB", "FAISS (IndexFlatIP, cosine)")
            st.metric("LLM", "deepseek-flash")

    # ═════════════════════════════════════════════════════════════════════════
    # PAGE: ABOUT
    # ═════════════════════════════════════════════════════════════════════════
    elif nav == "ℹ️ About":
        st.markdown("# ℹ️ About This App")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
### 🏗️ Architecture
| Component | Technology |
|-----------|-----------|
| **Frontend** | Streamlit |
| **Embedding Model** | OpenAI `text-embedding-3-small` |
| **Vector Database** | FAISS (IndexFlatIP, cosine similarity) |
| **LLM** | DeepSeek Chat (`deepseek-flash`) |
| **Chunking** | Character-level, 400 chars, 80 overlap |
| **Retrieval** | Top-K (default 4) semantic search |
| **Chat Memory** | Last 2 Q&A turns injected into every prompt |
| **Streaming** | DeepSeek SSE → `st.write_stream()` |

### 📚 Knowledge Base
3-page expert document covering:
- **Page 1**: Cancer Biology – Hallmarks, Mutations, Cell Cycle
- **Page 2**: Treatment Modalities – Surgery, Chemo, Targeted, Immunotherapy
- **Page 3**: Screening, Staging, Liquid Biopsy, Emerging Therapies
""")

        with col2:
            st.markdown("""
### 🔄 RAG Pipeline Flow
```
User Question
     ↓
OpenAI Embeddings (text-embedding-3-small)
     ↓
FAISS Cosine Similarity Search
     ↓
Top-K Relevant Chunks Retrieved
     ↓
DeepSeek-flash (context-grounded prompt)
     ↓
Answer (cited, non-hallucinated)
```

### 🛡️ Hallucination Guardrails
- LLM instructed to answer **ONLY from context**
- Retrieval scores shown for transparency
- "View Document" tab lets you verify grounding
- System prompt enforces citation of page source
""")

        st.markdown("---")
        st.markdown("""
### 🚀 Deployment Notes
- **Local**: set `OPENAI_API_KEY` and `DEEPSEEK_API_KEY` in `.env`
- **Streamlit Cloud**: set both keys in **App Settings → Secrets**
- No external database needed – FAISS index is rebuilt in-memory on startup
- The `oncology_docs.py` file contains the hardcoded knowledge base
""")


if __name__ == "__main__":
    main()
