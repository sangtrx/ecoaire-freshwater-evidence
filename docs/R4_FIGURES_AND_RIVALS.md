# R4 — Original figures, supplementary evidence, and independent freshwater rival

**TIB EcoAIRE 44/2026; reviewed 12 December 2026 (ICT).** This is an internally performed source audit, **not an independent external ecological review**. Source quotes are paraphrased or very short; original final PDFs and their supplementary file remain linked, not rehosted.

## Decision and source integrity

**Keep Lennon (2003), Dzialowski (2007), and Petruzzella (2018) as the public application's three primary studies.** Correct Petruzzella's previously conflated root outcomes and add source-linked supplementary mechanisms. Maintain Michelan et al. (2013) as a newly **full-text-verified** reserve, not an additional source coded as primary study. The main scientific claim remains bounded: empirical community resistance does **not** uniquely identify a general causal effect of native species count.

### Exact original material reviewed

| Document | Authoritative locator | SHA-256 of verified locally downloaded file | Evidence level |
| --- | --- | --- | --- |
| Petruzzella et al. (2018) published **article of record** | [DOI 10.3389/fpls.2018.00134](https://doi.org/10.3389/fpls.2018.00134) / [source PDF](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf) | `040d0b6e491dc700a1f53ee16345f00ab85f6be80d1f3956907c5024397cfd87` | Full article PDF, Methods pp. 3–4, Results p. 5, chart image panels pp. 6–8, visually inspected |
| Petruzzella et al. (2018), **Data_Sheet_1.PDF**, 6 pp. | [Original supplementary item on PMC OA S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC5811644.1/Data_Sheet_1.PDF) (as listed in PubMed Central JATS XML under `<supplementary-material id="SM1">`) | `533552bf5bf8bdf192d5ea9b7253ab2981de367c3ab5c9a11ae0d5c570cee6dc` | All six pages examined visually; five supplemental figures; **no raw 72-tank dataset** |
| Michelan, Thomaz & Bini (2013), published final article | [DOI 10.1371/journal.pone.0060004](https://doi.org/10.1371/journal.pone.0060004) / [original PLOS PDF](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0060004&type=printable) | `49a5eeff0d80efe09c825734d63851198009897169d644ccdb1178224dd4b690` | Complete 8-page final PDF, experimental Methods/Results pp. 2–4 and Table 1 visually inspected |
| Historical Hi-Knowledge biotic resistance expert workbook | [Original .xlsx](https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx) | `f5ed24711d66c39c70a0e53371c33ab72ffd0eb2c50701d7ba2ebbc577147e77` | Read-only worksheet row 117; expert **Supported**, habitat coded **Terrestrial**. Historical metadata preserved unaltered. |

## Pass 1 — Substantive scientific correction: two different root endpoints

The earlier R3 displayed both the **Fisher test of *sediment-attached colonization*** and the **generalized mixed model of *root formation/presence*** without clearly separating them.

**A — Sediment-attached invader colonization**: Petruzzella (2018), Methods printed p. 4, defines successful colonization as **at least one** of the two released *Lagarosiphon major* fragments having roots **attached to the substrate**. Results printed p. 5 count **4/6 bare** and **5/66 native-vegetated** tanks. The original Fisher comparison reports `p=0.002`, odds ratio `0.045` with native treatment in the comparison. This is a binary endpoint per **mesocosm tank**, not independent fragment observations.

**B — Root formation/presence**: Methods p. 4 separately describe a binomial generalized mixed model for whether invader roots **developed at all**. Figure 1A on **printed p. 6** plots the probability of root presence, with its own `χ²=9.25, p=0.002` and a fitted curve (its equation is printed inside the figure). Supplementary Figure **2**, original supplement p. **3**, illustrates aerial roots forming on floating propagules *before* reaching sediment. The paper does not publish the unaggregated tank outcomes needed to prove exactly how root-presence values map onto sediment-attachment values. **Treat them as distinct endpoints.**

**C — Conditional growth endpoints**: Figure 1B, printed p. 6, root biomass given roots present: **χ²=11.19, p<0.001**. Figure 2A, shoot dry biomass: **F=14.81, p<0.001**. Figure 2B, root:shoot ratio **given roots present**: **χ²=8.87, p=0.002**. Figure 2C, relative growth rate: **F=11.75, p=0.001**. These numeric annotations are visible **inside original PDF plots**. They are **not printed as selectable page text**: `pdftotext` (or an HTML-text search) fails to find the numeric values. Visual PDF inspection at high resolution confirms them. Therefore any automated checker that merely verifies that the page contains "FIGURE 1" or "FIGURE 2" is a **location check**, not a numerical-content check.

**Implication for R3 sensitivity:** the exploratory **3/24 one-native vs 2/42 two–four-native** result (`Fisher p=0.344876`), reconstructed from colonized **sediment-attached tanks**, cannot rebut the **different Figure 1A root-formation** mixed model. It is a sensitivity analysis on attached colonization only; it also ignores block, identity and species-composition effects. The numerical coincidence of two paper-reported `p=0.002` tests does **not** make them the same estimand. Do not interpret a naive discrepancy between the Figure 1A logistic curve and the 9 sediment-attached tanks as evidence of author error: they may represent different outcomes.

## Pass 2 — What the original supplementary PDF actually supports

| Original PDF page / image | What is observed or specified | What must **not** be inferred |
| --- | --- | --- |
| p. **2**, Supplementary Fig. **1** | Photograph of 72-container greenhouse layout. | Photo alone does not prove treatment randomization, response measurement reliability or ecological transfer to lakes. |
| p. **3**, Supplementary Fig. **2** | Image and caption describe floating invader fragments forming aerial roots and later settling into sediment. | Roots present ≠ necessarily colonized sediment, and a photograph is not event-level quantitative data. |
| p. **4**, Supplementary Fig. **3** | Photographs of rooted native *Myriophyllum* and *Potamogeton* canopies beneath *Lagarosiphon* fragments, consistent with a **physical obstruction** pathway. | Canopy obstruction was **not separately randomized** against native biomass, species identity and nutrient uptake; cannot declare a causal mediation effect from an image. |
| p. **5**, Supplementary Fig. **4** | Mean pore-water nitrate/phosphate trajectories for 12 treatments, **n=6 per treatment**. Nitrate largely declines; phosphate trajectories differ by assemblage. | Concentrations are observational outcomes of the treatments. No original mesocosm-level variances, uncertainty intervals or nutrient-only manipulation is supplied by the graph. |
| p. **6**, Supplementary Fig. **5** | Mean water-column nitrate/phosphate trajectories for the same treatments, **n=6 per treatment**, with occasional transients. | Cannot infer a quantified effect of nutrient depletion on invader colonization; not a measured intervention mediator with identified causal effect. |

These figures are a **real scientific source improvement** over merely repeating an author's mechanism discussion. They narrow plausible interpretations without settling which pathway caused the observed contrast. No machine-assisted extrapolation of numeric plot points is claimed.

## Pass 3 — Rival study full-text read: Michelan et al. (2013)

**Study:** Thaisa S. Michelan, Sidinei M. Thomaz & Luis M. Bini, *Native Macrophyte Density and Richness Affect the Invasiveness of a Tropical Poaceae Species*, **PLOS ONE 8(3):e60004**. Original final [PDF](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0060004&type=printable), printed pp. **2–4**, Methods/Results/Table 1. Direct experiment on non-native *Urochloa arrecta* and five native plants from the upper Paraná basin in **shallow-water greenhouse trays**.

- **Richness experiment:** 60 shallow-water trays, native richness **0/1/3/5 species**: 5 empty controls, 15 monoculture trays, 30 three-species trays, 10 five-species trays. Native shoot density was **15 plants/tray** across planted treatment levels. After **120 days** of native growth, each tray received **eight invader fragments** for **75 days**; outcomes included invader sprout length, aboveground dry mass and root dry mass.
- **Density experiment:** **85** separate trays, native densities 0,1,3,5,7,10 individuals of each of five species, with ten no-native controls and three replicates per species-density level; **four invader fragments** introduced after native development. Not the same experimental unit, vessel size or inoculum as Experiment 1.
- **Statistics, original Table 1 p. 4:** in the multivariable first-experiment model, native **richness** was negatively associated with invader sprout length (`p=0.015`) and invader root dry mass (`p=0.026`); its coefficient for invader aboveground mass was **not significant (`p=0.657`)**. The source includes native root/aboveground biomass terms and interactions, with outcomes after exclusion of a large Cook's-distance outlier; authors report conclusions were qualitatively similar with that outlier retained. The source MANOVA among monocultures reported `p=0.242`: *not evidence that all species have identical competitive properties*, but no detected monoculture difference under this experiment. Density experiment species × density interaction on sprout length `F(4,75)=5.8, p<0.01`, showing density-response heterogeneity.
- **Provenance conflict, never overwritten:** original expert-annotated Hi-K workbook **row 117** labels this paper **Supported** yet its habitat code is **Terrestrial**; the original published article describes shallow-water trays, macrophytes and freshwater origins. This reflects a **historical taxonomy/context discrepancy**, not a license to silently edit curator labels or assert a truly submerged freshwater ecosystem identical to Petruzzella's.
- **Scientific contrast:** Michelan investigates *richness plus biomass* and a separate *single-species density* intervention; Petruzzella emphasizes *rooted functional identity / selection*. Taken together, they show native plants and density/identity matter but mechanisms and endpoints differ. We should not imply Michelan independently isolates richness from all native growth, residual composition differences or biomass (it controls initial **plant count**, not necessarily realized native biomass).

**Candidate decision:** Michelan is now a **FULL-TEXT-VERIFIED reserve**, not merely abstract-level. It could replace one of the selected three in a future revised scientific narrative; however, the primary trio remains more explicitly varied across **nutrient-plankton detection, food-web establishment and submerged macrophyte rooting/growth**, while Michelan shares Petruzzella's greenhouse plant/fragment-growth context and its historical habitat code adds interpretive uncertainty. No change to the official three-paper UI is justified in this research pass.

## Pass 4 — Hostile review of causal language, validity and provenance

**P0 corrected in R4:** avoid conflating substrate-attached colonization with **root formation** on Figure 1A; distinguish original paper Fisher p=.002, original mixed-model χ² p=.002, and post-hoc **attached-colonization-only** p=.345. Both empirical endpoints are useful, but one cannot be used to falsify the other.

**P1 tracked:** Figure annotation statistics are embedded within raster/vector graphics, so their absence from extracted text is **not** evidence of fabricated numbers; verifying a figure name on page does **not** verify the numeric panel labels. Source visual verification and manual evidence pins are distinct from deterministic PDF SHA/page-text tests.

**P1 tracked:** Supplementary physical barrier, nitrate and phosphate figures supply plausibility and temporal description, not treatment-level causal mediation; no raw mesocosm table or block-by-treatment values recovered, so do not claim original GLMM replication.

**P1 tracked:** Michelan contains a directly relevant independent freshwater-related controlled alternative; report both its experiment-specific successes and inconsistent historical **Terrestrial** code. Its two experiment arms are not pooled. Multiple reported p-values and a removed outlier require guarding against naive single-number reasoning.

**Decision:** keep the three full-text selected papers, but qualify Petruzzella conclusions. Cross-paper synthesis remains **CONDITIONAL scientific content GO for public, traceable discussion**; **independent scientific approval NOT RUN** and screening submission remains unsent.

## Reproducibility and source boundaries

- Three selected published PDFs and their SHA hashes: `docs/RESEARCH.md`, original source links in README.
- New Petruzzella supplementary PDF: [PMC OA S3 object](https://pmc-oa-opendata.s3.amazonaws.com/PMC5811644.1/Data_Sheet_1.PDF), 410,401 bytes, 6 pages, SHA-256 as above.
- Michelan original final PDF: [PLOS publisher](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0060004&type=printable), SHA-256 as above.
- Original workbook: [Hi-Knowledge XLSX](https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx), original row 117 metadata directly inspected.
- `python3 scripts/check_evidence.py` tests H/O/C/E structure and **semantic separation**; `python3 scripts/check_source_pins.py --pdf-dir ORIGINAL` verifies the three main PDFs' physical pages **only**; `scripts/audit_petruzzella_colonization.py` reproduces the derived **sediment-attached** counts. **No OCR-based numeric validation, no recreated experimental raw data, and no external scientific reviewer were used.**
