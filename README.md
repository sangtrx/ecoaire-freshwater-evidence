# EcoAIRE · Freshwater evidence explorer

**TIB candidate screening task · Ref. 44/2026.** A small, reproducible comparison of three original freshwater studies under the Hi-Knowledge **biotic resistance hypothesis**. This is independent applicant research work, not an official TIB/Hi-K app.

**Live app:** Deployment pending local and real-site verification (this line must be replaced after GitHub Pages succeeds; do not treat as working URL).

## What is being compared

- Lennon, Smith & Dzialowski (2003). *Invasibility of plankton food webs along a trophic state gradient*. Oikos 103:191–203. DOI [10.1034/j.1600-0706.2003.12260.x](https://doi.org/10.1034/j.1600-0706.2003.12260.x).
- Dzialowski, Lennon & Smith (2007). *Food web structure provides biotic resistance against plankton invasion attempts*. Biological Invasions 9:257–267. DOI [10.1007/s10530-006-9030-8](https://doi.org/10.1007/s10530-006-9030-8).
- Gu et al. (2014). *Species diversity defends against the invasion of Nile tilapia (Oreochromis niloticus)*. Knowledge and Management of Aquatic Ecosystems 414:07. DOI [10.1051/kmae/2014018](https://doi.org/10.1051/kmae/2014018).

### Research provenance

- Original Hi Knowledge hypothesis network: https://v2020.hi-knowledge.org/invasion-biology/
- Original expert-annotated sheet: https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx ; selected rows **94, 56, 71**.
- Research/evidence: [data/evidence.json](data/evidence.json) (authored paraphrases and precise source pins); [data/hi_knowledge_annotations.csv](data/hi_knowledge_annotations.csv) (selected expert-indexed entries); [docs/RESEARCH.md](docs/RESEARCH.md) (hostile internal scientific review); [docs/METHODOLOGY.md](docs/METHODOLOGY.md) (one-page methods).

**Critical distinction:** 2003 and 2007 explore introduced zooplankton establishment; 2014 measures growth/catch of *already established* tilapia. None of these three isolates a universal causal effect of species count. Historical expert labels are *not* a substitute for source-based adjudication.

### Reproducibility

At this Phase 1 milestone, all data files are plain UTF-8 JSON/CSV; Python standard-library validation is in `scripts/check_evidence.py`. The original papers and expert workbook remain accessible at their source URLs; copyright-protected PDFs are not mirrored here. No backend, paid API, or framework. The actual app/Pages deployment and screenshots will be added at subsequent milestones.

### AI-assisted tools disclosure (mandatory)

**ChatGPT (OpenAI GPT-6)** was used to discover sources, inspect and compare full scientific papers and the expert-annotated workbook, draft the H/O/C/E matrix and adversarial scientific critique, and write/assist with code and documentation. Python standard-library scripts, PDF text extraction, and GitHub CLI were used for deterministic retrieval and verification. All claims are presented with source URLs and specific page/section/figure pins; source-grounding does not guarantee scientific correctness. **No external independent scientific or human review is claimed.** Final scientific and submission approval remains with the applicant.
