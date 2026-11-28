"""
Hardcoded 3-page oncology/cancer knowledge base document.
Each item in PAGES is treated as one "page" of the document.
"""

PAGES = [
    {
        "page": 1,
        "title": "Cancer Biology – Hallmarks, Mutations, and Cell Cycle",
        "content": """
Page 1 – Cancer Biology: Hallmarks, Mutations, and Cell Cycle

WHAT IS CANCER?
Cancer is a collection of related diseases in which some of the body's cells begin to divide
without stopping and spread into surrounding tissues. Cancer can start almost anywhere in
the human body, which is made up of trillions of cells. Normally, human cells grow and
divide to form new cells as the body needs them. When cells grow old or become damaged,
they die, and new cells take their place. When cancer develops, however, this orderly
process breaks down.

THE SIX HALLMARKS OF CANCER (Hanahan & Weinberg, 2000):
1. Sustaining Proliferative Signaling – Cancer cells continuously stimulate their own growth
   by producing growth factors (e.g., RAS pathway mutations in ~30% of all cancers).
2. Evading Growth Suppressors – Tumor suppressor genes such as TP53 (the "guardian of
   the genome") and RB1 are inactivated; TP53 mutations occur in >50% of all human cancers.
3. Resisting Cell Death – Upregulation of anti-apoptotic proteins (BCL-2, BCL-XL) allows
   cancer cells to evade programmed cell death. BCL-2 overexpression is a hallmark of
   follicular lymphoma driven by the t(14;18) chromosomal translocation.
4. Enabling Replicative Immortality – Telomerase reactivation (hTERT) allows unlimited
   cell division. Telomerase is active in ~85% of all cancers.
5. Inducing Angiogenesis – Tumors secrete VEGF (Vascular Endothelial Growth Factor)
   to recruit new blood vessels, essential for tumor growth beyond 1–2 mm in diameter.
6. Activating Invasion & Metastasis – Loss of E-cadherin and epithelial-to-mesenchymal
   transition (EMT) allows cells to invade adjacent tissue and distant organs.

Revised hallmarks (2011 & 2022) added:
- Reprogramming Energy Metabolism (Warburg Effect: aerobic glycolysis)
- Evading Immune Destruction
- Unlocking Phenotypic Plasticity
- Non-mutational Epigenetic Reprogramming
- Polymorphic Microbiomes
- Senescent Cells in the Tumor Microenvironment

DRIVER MUTATIONS vs. PASSENGER MUTATIONS:
Driver mutations confer selective growth advantage: examples include KRAS G12D (pancreatic,
colorectal, lung cancer), EGFR L858R (non-small cell lung cancer), BRAF V600E (melanoma,
thyroid cancer), HER2 amplification (breast cancer, gastric cancer), and ALK fusion
(non-small cell lung cancer). Passenger mutations accumulate but do not drive progression.

THE CELL CYCLE AND CANCER:
The cell cycle is regulated by cyclins (D, E, A, B) and cyclin-dependent kinases (CDK4/6,
CDK2). The G1/S checkpoint, enforced by RB1 phosphorylation, is the primary restriction
point. CDK4/6 inhibitors (palbociclib, ribociclib, abemaciclib) exploit this in HR+/HER2-
breast cancer, dramatically improving progression-free survival. The spindle assembly
checkpoint ensures chromosomal fidelity during mitosis; its failure leads to aneuploidy,
a common feature of cancer cells.

ONCOGENES vs. TUMOR SUPPRESSOR GENES:
- Oncogenes require only one mutant allele (dominant gain-of-function): KRAS, MYC, EGFR.
- Tumor suppressors require two-hit inactivation (Knudson hypothesis): TP53, BRCA1/2, APC.
- BRCA1/2 mutations impair homologous recombination DNA repair, explaining hereditary breast
  and ovarian cancer syndromes. PARP inhibitors exploit synthetic lethality in BRCA-deficient
  tumors (olaparib, niraparib, rucaparib).
"""
    },
    {
        "page": 2,
        "title": "Cancer Treatment Modalities – Surgery, Radiation, Chemotherapy, Targeted Therapy, Immunotherapy",
        "content": """
Page 2 – Cancer Treatment Modalities

SURGERY:
Surgery remains the primary curative approach for solid tumors when disease is localized.
Advances include minimally invasive laparoscopic/robotic surgery (da Vinci system),
Mohs surgery for skin cancers, and sentinel lymph node biopsy to stage melanoma and breast
cancer without full axillary dissection. Surgical margins (R0 = no residual tumor) are the
strongest predictor of local recurrence. Cytoreductive surgery (debulking) followed by
intraperitoneal chemotherapy (HIPEC) is used in peritoneal carcinomatosis from colorectal
and ovarian cancers.

RADIATION THERAPY:
Radiation damages DNA, primarily through double-strand breaks. Types include:
- External Beam Radiation Therapy (EBRT): 3D-CRT, IMRT, VMAT for prostate, head/neck, CNS.
- Stereotactic Radiosurgery (SRS/SBRT): high-dose, few-fraction treatment for brain metastases
  (Gamma Knife, CyberKnife) and early-stage lung cancer.
- Brachytherapy: internal radiation (Ir-192 seeds for prostate cancer, Cs-137 for cervical cancer).
- Proton therapy: Bragg peak spares surrounding tissue; preferred for pediatric tumors and skull base.

CHEMOTHERAPY:
Chemotherapy agents classified by mechanism:
- Alkylating agents: cyclophosphamide, cisplatin, carboplatin, oxaliplatin – cross-link DNA strands.
  Cisplatin-based regimens are backbone of testicular, bladder, and lung cancer treatment.
- Antimetabolites: 5-fluorouracil (5-FU), methotrexate, gemcitabine – disrupt nucleotide synthesis.
  5-FU + leucovorin is cornerstone of colorectal cancer treatment (FOLFOX, FOLFIRI regimens).
- Taxanes: paclitaxel, docetaxel – stabilize microtubules, blocking mitosis; used in breast,
  ovarian, lung, and prostate cancers.
- Anthracyclines: doxorubicin, epirubicin – intercalate DNA; cornerstone of breast lymphoma
  regimens (AC, CHOP); limited by cumulative cardiotoxicity.
- Topoisomerase inhibitors: irinotecan, etoposide, topotecan.
- Vinca alkaloids: vincristine, vinblastine – depolymerize microtubules.

TARGETED THERAPY:
Targeted agents exploit specific molecular alterations:
- EGFR inhibitors: erlotinib, gefitinib, osimertinib (3rd gen, T790M resistant) for EGFR-mutant NSCLC.
- ALK inhibitors: crizotinib (1st gen), alectinib (2nd gen), lorlatinib (3rd gen) for ALK+ NSCLC.
- BRAF/MEK inhibitors: dabrafenib + trametinib for BRAF V600E melanoma; vemurafenib + cobimetinib.
- HER2-targeted: trastuzumab (Herceptin), pertuzumab, T-DM1, trastuzumab deruxtecan (T-DXd)
  for HER2+ breast and gastric cancer.
- CDK4/6 inhibitors: palbociclib, ribociclib, abemaciclib for HR+/HER2- advanced breast cancer.
- BCR-ABL inhibitors: imatinib (Gleevec) revolutionized CML treatment (97% cytogenetic remission).
- PARP inhibitors: olaparib, niraparib, rucaparib for BRCA-mutated breast, ovarian, pancreatic cancer.
- VEGF/VEGFR inhibitors: bevacizumab (anti-VEGF antibody), sunitinib, sorafenib (TKIs).

IMMUNOTHERAPY:
Immune checkpoint inhibitors (ICIs) have transformed oncology:
- PD-1 inhibitors: pembrolizumab (Keytruda), nivolumab (Opdivo).
- PD-L1 inhibitors: atezolizumab, durvalumab, avelumab.
- CTLA-4 inhibitor: ipilimumab (Yervoy); often combined with nivolumab (CheckMate trials).
- Key predictive biomarkers: PD-L1 TPS ≥50%, TMB-H (≥10 mut/Mb), MSI-H/dMMR (pembrolizumab
  received tumor-agnostic FDA approval for MSI-H solid tumors in 2017).
- CAR-T cell therapy: CD19-directed (axicabtagene ciloleucel, tisagenlecleucel) for relapsed/
  refractory DLBCL and ALL; BCMA-directed (idecabtagene vicleucel) for multiple myeloma.
- Bispecific antibodies: blinatumomab (CD19×CD3) for B-ALL; glofitamab for DLBCL.
- Immune-related adverse events (irAEs): pneumonitis, colitis, hepatitis, endocrinopathies –
  managed with corticosteroids; grade 3–4 events require ICI discontinuation.
"""
    },
    {
        "page": 3,
        "title": "Cancer Screening, Staging, Liquid Biopsy, and Emerging Therapies",
        "content": """
Page 3 – Cancer Screening, Staging, Liquid Biopsy, and Emerging Therapies

CANCER STAGING (TNM System – AJCC 8th Edition):
The TNM staging system is the universal framework for describing cancer extent:
- T (Tumor): size and local invasion (T1–T4; Tis = carcinoma in situ).
- N (Nodes): regional lymph node involvement (N0 = none; N1–N3 = increasing involvement).
- M (Metastasis): distant spread (M0 = none; M1 = present; M1a/b/c for some cancers).
Stage grouping: Stage I (early, localized) → Stage IV (distant metastases, generally incurable
but increasingly manageable with modern therapies).

5-Year Survival Rates (SEER database, US population):
- Stage I breast cancer: ~99%   |  Stage IV breast cancer: ~28%
- Stage I lung cancer:  ~61%   |  Stage IV lung cancer:   ~7%
- Stage I colorectal:   ~91%   |  Stage IV colorectal:    ~14%
- Testicular cancer (all stages): ~95% (highly chemo-sensitive)
- Pancreatic cancer (all stages): ~12% (most diagnosed at Stage IV)

POPULATION SCREENING GUIDELINES (US Preventive Services Task Force):
- Breast cancer: Annual mammography ages 40–74 (Grade B recommendation).
- Cervical cancer: Pap smear every 3 years (ages 21–65) or Pap + HPV co-test every 5 years.
  HPV vaccination (Gardasil-9, covering HPV 16/18) prevents ~90% of cervical cancers.
- Colorectal cancer: Colonoscopy every 10 years (ages 45–75); FIT test annually; Cologuard
  stool DNA test every 1–3 years.
- Lung cancer: Annual low-dose CT (LDCT) for adults 50–80 with ≥20 pack-year smoking history
  who currently smoke or quit within past 15 years (Grade B).
- Prostate cancer (PSA): Individualized decision-making ages 55–69 (Grade C).
- Skin cancer: Annual full-body skin exam especially for fair-skinned individuals and those with
  atypical nevi or family history of melanoma.

TUMOR BIOMARKERS:
Serum biomarkers used in diagnosis and monitoring:
- PSA (Prostate-Specific Antigen): prostate cancer screening and recurrence monitoring.
- CA-125: ovarian cancer monitoring (not specific for screening).
- CEA (Carcinoembryonic Antigen): colorectal cancer, lung, breast; monitoring recurrence.
- AFP (Alpha-Fetoprotein): hepatocellular carcinoma, testicular germ cell tumors.
- CA 19-9: pancreatic cancer (elevated in ~80%; not diagnostic alone).
- HER2/neu: overexpressed in ~20% of breast cancers; guides trastuzumab eligibility.
- BRCA1/2 germline testing: recommended for all women with ovarian cancer and high-risk breast cancer.

LIQUID BIOPSY:
Liquid biopsy analyzes circulating tumor DNA (ctDNA), circulating tumor cells (CTCs), and
exosomes from a simple blood draw:
- ctDNA: fragments of tumor DNA shed into bloodstream. Detected by NGS or digital PCR.
  Used for treatment monitoring, minimal residual disease (MRD) detection, early recurrence.
- Clinical applications:
  * Guardant360 (FDA-approved): comprehensive ctDNA panel for solid tumors.
  * FoundationOne Liquid CDx: FDA-approved companion diagnostic for multiple targeted therapies.
  * Signatera (Natera): tumor-informed MRD assay; shown to predict recurrence months before
    radiologic progression in colorectal, breast, and bladder cancers.
- Limitations: sensitivity ~70–90% (misses low-shedding tumors); specificity challenges from
  clonal hematopoiesis of indeterminate potential (CHIP).

EMERGING THERAPIES:
1. Antibody-Drug Conjugates (ADCs): Precision chemotherapy delivery.
   - Trastuzumab deruxtecan (T-DXd / Enhertu): HER2-targeted ADC with deruxtecan payload;
     approved for HER2+ breast, HER2-low breast, HER2+ gastric, and HER2-mutated NSCLC;
     revolutionizing HER2-low breast cancer (a previously unactionable category).
   - Sacituzumab govitecan (Trodelvy): TROP2-targeted; approved for triple-negative breast cancer
     and urothelial carcinoma.

2. Personalized Cancer Vaccines:
   - mRNA neoantigen vaccines (Moderna + Merck – mRNA-4157/V940): Phase 2 trial showed 44%
     reduction in recurrence/death versus pembrolizumab alone in high-risk resected melanoma.
   - Mechanism: tumor biopsy → NGS identifies personal neoantigens → mRNA vaccine induces
     T-cell response against patient-specific tumor antigens.

3. KRAS Inhibitors (a long-sought target):
   - Sotorasib (Lumakras): first approved KRAS G12C inhibitor (AMG 510); approved for KRAS G12C
     NSCLC and colorectal cancer.
   - Adagrasib (Krazati): 2nd-generation KRAS G12C inhibitor with CNS penetration.
   - Pan-KRAS and G12D inhibitors are in clinical trials.

4. Epigenetic Therapies:
   - DNMT inhibitors: azacitidine, decitabine – used for MDS and AML.
   - HDAC inhibitors: vorinostat, romidepsin – for cutaneous T-cell lymphoma.
   - EZH2 inhibitors: tazemetostat – for epithelioid sarcoma and follicular lymphoma (EZH2-mutant).

5. Radiopharmaceuticals:
   - Lutetium-177 PSMA (Lu-177-PSMA-617 / Pluvicto): targeted radionuclide therapy for
     PSMA-positive metastatic castration-resistant prostate cancer (mCRPC); VISION trial showed
     significant OS improvement; approved by FDA in 2022.
   - Lu-177 DOTATATE (Lutathera): for somatostatin receptor-positive gastroenteropancreatic NETs.
"""
    }
]

def get_all_text() -> str:
    """Return all pages concatenated into a single string."""
    return "\n\n---\n\n".join(
        f"=== {p['title']} ===\n{p['content']}" for p in PAGES
    )

def get_page_text(page_num: int) -> str:
    """Return the text for a specific page (1-indexed)."""
    for p in PAGES:
        if p["page"] == page_num:
            return f"=== {p['title']} ===\n{p['content']}"
    return ""
