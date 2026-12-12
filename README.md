# EcoAIRE · Freshwater biotic-resistance evidence explorer

**TIB candidate screening exercise · Ref. 44/2026.** An evidence-traceable comparison of **three original freshwater ecology experiments** grounded in the [Hi-Knowledge Invasion Biology hypothesis network](https://v2020.hi-knowledge.org/invasion-biology/). Applicant-produced work, not an official TIB or Hi-Knowledge product.

**Public interactive application:** **https://sangtruong.me/ecoaire-freshwater-evidence/**

## Research question and selected publications

How do freshwater studies differ in what they mean by biotic resistance, what they experimentally change, and what observed outcome counts as a successful invasion?

1. **Lennon, Smith & Dzialowski (2003).** *Invasibility of plankton food webs along a trophic state gradient*. **Oikos 103:191–203**. [DOI](https://doi.org/10.1034/j.1600-0706.2003.12260.x) · [Original author-hosted PDF](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf). Nutrients manipulated; native biodiversity observed. Expert Excel row **94: Questioned**.
2. **Dzialowski, Lennon & Smith (2007).** *Food web structure provides biotic resistance against plankton invasion attempts*. **Biological Invasions 9:257–267**. [DOI](https://doi.org/10.1007/s10530-006-9030-8) · [Original author-hosted PDF](https://lennonlab.github.io/assets/publications/Dzialowski_etal_2007.pdf). Native zooplankton manipulated; defined population persistence/increase. Expert Excel row **56: Supported**.
3. **Petruzzella, Manschot, van Leeuwen, Grutters & Bakker (2018).** *Mechanisms of Invasion Resistance of Aquatic Plant Communities*. **Frontiers in Plant Science 9:134**. [DOI](https://doi.org/10.3389/fpls.2018.00134) · [Original open-access publisher PDF](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf). Native submerged-plant richness/functional identity manipulated; alien fragment rooting and growth measured. **Not coded in the original expert workbook** (2018 publication).

**Core inference:** A detected invader (2003), an animal population persisting above its initial density (2007), and an alien plant fragment forming roots/growing (2018) are *not the same outcome*. Evidence supportive of community-level biotic resistance does not uniquely identify native species richness as the cause. The original Hi-Knowledge historical coding is visibly separated from our own qualified interpretations.

## What the app does

Choose **H (Hypothesis), O (Operationalization), C (Context), or E (Evidence)** to compare three papers side by side. Each card shows source-linked original PDF page/section/figure pins, historical annotation status and critical limitations. The **Measurement / Meaning** view explains which differences are changes in metric versus changes in the biological success criterion. Filter reference pins by publication in **Sources**. Designed for desktop and mobile, keyboard and screen-reader accessible.

### Screenshots — captured from the deployed GitHub Pages site

![Desktop three-study comparison](screenshots/desktop-comparison.png)

![Mobile evidence comparison](screenshots/mobile-comparison.png)

## Sources, extracted material and reproducibility

- Official Hi-Knowledge [network](https://v2020.hi-knowledge.org/invasion-biology/) and [expert-annotated Excel](https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx).
- [Structured original-paper H/O/C/E source pins](data/evidence.json), [selected historical Excel entries](data/hi_knowledge_annotations.csv), and [source-grounded scientific review](docs/RESEARCH.md).
- [R10 2018/2020 source-and-raw-data cross-study audit](docs/R10_CROSS_STUDY_ENDPOINT_TRANSPORT_AND_RAW_DATA.md): original published *attachment* contrasts (2018 vs 2020), 48 genuine author-deposited 2020 Dryad tanks, exact Figure 2 reproduction, and Michelan 2013 expert-coded freshwater alternative. [Read-only source-checking script](scripts/audit_petruzzella2020_crossstudy.py). Three selected app papers **unchanged**.
- [R9 original Petruzzella identity and uncertainty audit](docs/R9_PRIMARY_COMPOSITION_AND_UNCERTAINTY.md): source-PDF-verified native planting versus bare attached colonization, all five planted successes in U-containing compositions, and the unbalanced 1/4/6/1 assemblage structure. The [2018 source-count script](scripts/audit_petruzzella_colonization.py) now accepts `--original-pdf`.
- [R8 primary-paper uncertainty and Sperfeld predecessor-manuscript audit](docs/R8_PRIMARY_EFFECT_AND_SPERFELD_MANUSCRIPT.md): published-original Dzialowski 4/8 versus 0/16 interval and sensitivity, plus indexed original 2009 prepublication manuscript kept distinct from 2010 journal final PDF. Reproducible [stdlib exact audit](scripts/audit_dzialowski_2007_uncertainty.py). No new fourth study.\n- [R7 final-presence vs positive-biomass audit](docs/R7_TWO_PART_OUTCOME_VALIDITY.md): original 2025 Calvo Zenodo tanks checked for **final Y>0** versus **conditional positive mean biomass** without treating final absence as failure of initial establishment. Descriptive external context only; does not add an app paper.
- [R6 taxon-specific falsification](docs/R6_TAXON_SPECIFIC_FALSIFICATION.md): decomposes a misleading pooled wetland-colonizer outcome into *non-native, hybrid and native* taxa, with fixed-nitrogen-stratum sensitivity on [Calvo 2025 original data](https://doi.org/10.5281/zenodo.14983664). Research context only; three selected papers unchanged.
- [R5 external-validity/source-version research](docs/R5_EXTERNAL_VALIDITY_AND_SOURCE_VERSIONS.md): original 2010 Taylor thesis versus the distinct 2012 journal abstract, plus a [source-hash verified, site-stratified descriptive audit](scripts/audit_calvo2025_context.py) of public [2025 Calvo Zenodo wetland data](https://doi.org/10.5281/zenodo.14983664). External context **only**, not a fourth primary H/O/C/E case or a raw-data refit of the three selected papers.
- [R4 figure and supplementary-material audit](docs/R4_FIGURES_AND_RIVALS.md): visually verifies chart-only statistical annotations, separates sediment-attached colonization from any root formation, and compares the complete Michelan et al. (2013) original paper. See [original supplementary PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC5811644.1/Data_Sheet_1.PDF) (not redistributed).
- [One-page methodology](docs/METHODOLOGY.md), [R3 multi-pass scientific audit](docs/R3_MULTIPASS_RESEARCH.md), [excluded Gu (2014) candidate audit](docs/CANDIDATE_AUDIT.md) with [published aggregate site numbers](data/gu2014_published_site_aggregates.csv) and a bounded numerical consistency script.
- [Reconstructed Petruzzella sediment-attached colonization counts](data/petruzzella2018_treatments.csv) and [exact-test sensitivity check](scripts/audit_petruzzella_colonization.py): **4/6 bare vs 5/66 planted** mesocosms rooted, but a *post-hoc* comparison **3/24** (one native) vs **2/42** (two or four natives) yields `Fisher p≈0.345`. These are published-summary calculations, **not** a re-fit of the source's block-adjusted model.
- [Independent-of-browser source-pin validator](scripts/check_source_pins.py) confirms exact original downloaded PDF checksums **and** 21 anchored PDF-page excerpts. [QA receipt](docs/QA.md) records technical deployment checks separately from scientific-review status.
- Complete original copyrighted journal PDFs and the private employer invitation are **not** published, only linked. Our own extracted notes, selected worksheet metadata and scripts are provided.

### Run locally — no build process

```sh
python3 -m http.server 8000
# Open http://localhost:8000/
python3 scripts/check_evidence.py
python3 scripts/audit_gu2014_site_summaries.py
python3 scripts/audit_petruzzella_colonization.py --original-pdf /path/to/original-Petruzzella_2018.pdf
python3 scripts/audit_dzialowski_2007_uncertainty.py --original-pdf /path/to/Dzialowski_2007_BiologicalInvasions.pdf
python3 scripts/audit_petruzzella2020_crossstudy.py \
  --publisher-2020 /path/to/Petruzzella_2020_ScientificReports_original.pdf \
  --dryad-xlsx /path/to/Petruzzella_2020_Dryad_v2_RawData_original.xlsx \
  --publisher-2018 /path/to/Petruzzella_2018_Frontiers.pdf
# Optional external-validation context: bring the unmodified Zenodo 2025 original ZIP locally
python3 scripts/audit_calvo2025_context.py --zenodo-zip /path/to/Calvo_2025_original.zip
node --check app.js  # optional, if Node is installed
```

To independently validate source anchor positions, separately retrieve the three original PDFs into a folder using the original links above, naming them `Lennon_2003_Oikos.pdf`, `Dzialowski_2007_BiologicalInvasions.pdf` and `Petruzzella_2018_Frontiers.pdf` (the source hashes are in `data/evidence.json`), install the `pdftotext` utility from Poppler, then run:

```sh
python3 scripts/check_source_pins.py --pdf-dir /path/to/original-pdfs --supplementary-pdf /path/to/Data_Sheet_1.PDF
```

No dependencies are needed for the app: static HTML, CSS, JavaScript and JSON, served as GitHub Pages from public `main`. No backend, paid service, GitHub Actions, trackers or API keys.

## Review limits

The source document, its experimental design and reported statistics have been checked, but **underlying experiment-level data were not available for independent statistical re-estimation**. Petruzzella measures sediment-attached colonization (p.5) and separately models root presence/formation (Fig.1A); the post-hoc p≈0.345 pertains **only to attached colonization** and does not challenge the authors' distinct root-formation model. The 2018 paper shows strong *any-native-plants vs bare* colonization resistance, but four native species had only one unique composition with six tank replicates, and richness-only causality remains unidentified. The 2003 study randomized nutrients rather than diversity; the 2007 study altered richness and biomass together; the 2018 study's 12 assemblages combine richness with plant identity. Historical expert codes are not causal proof. **No independent scientist or externally commissioned reviewer has approved this submission.** Applicant review and explicit final email approval are outstanding.

## AI-assisted tools disclosure (required)

**ChatGPT (OpenAI GPT-6)** assisted with source discovery, original-paper reading and annotation, critical scientific review, drafting the H/O/C/E comparison, code and documentation, and identifying discrepancies requiring checks. Python standard-library scripts, Poppler PDF extraction, Crossref metadata lookup, Git/GitHub CLI, and real Chrome browser interaction were used for deterministic or UI verification. AI-assisted text is **not** represented as author-verified raw scientific measurements, and no independent human or external-model scientific review is claimed. The applicant is responsible for final validation and submission.
