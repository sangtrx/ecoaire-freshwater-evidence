# R3 multi-round scientific audit — TIB EcoAIRE 44/2026

**R4 correction:** The original 2018 study's Fisher-test *sediment-attached colonization* and Figure 1A GLMM *root presence/formation* are different documented endpoints. The p≈0.345 post-hoc sensitivity below cannot be compared directly with the root-formation χ² test. Also, four statistics appear only INSIDE figures and were directly visually verified, not captured by text extraction. See [R4 primary-figure audit](R4_FIGURES_AND_RIVALS.md).

**Research question:** What, precisely, does a three-paper comparison reveal about the Hi-Knowledge *biotic resistance hypothesis* in freshwater systems, and which apparent conclusions fail under adversarial checks?

**Status:** source-grounded internal multi-pass critique. **This is NOT an independent reviewer report**, an experimental reanalysis, or applicant approval. The original screening PDF does not require that all three selected papers be indexed in the expert Excel, only that the network hypothesis be chosen and the expert sheet inspected. We keep [the one-page submitted methodology](METHODOLOGY.md) separate from this detailed audit.

**Evidence labels used below:** **SOURCE** = read in original final published paper PDF; **WORKBOOK** = original historical expert XLSX; **DERIVED** = arithmetic from published totals, not raw data; **CONTEXT** = secondary published abstract or bibliographic metadata only; **INFERENCE** = critic's claim requiring explicit limitations.

## Pass 1 — Task, hypothesis, expert-coding lineage, bibliographic identity

**SOURCE:** the TIB task states four components H/O/C/E and requires three freshwater publications that meaningfully differ in interpretation, measurement, or testing. It also explicitly asks to distinguish altered measures from altered **hypothesis meaning**. There is no requirement to restrict the three papers to the historical Excel list.

**WORKBOOK:** the actual Hi-Knowledge [Biotic resistance expert XLSX](https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx) has byte SHA-256 `f5ed24711d66c39c70a0e53371c33ab72ffd0eb2c50701d7ba2ebbc577147e77`. Its OOXML core metadata reports **last modified 2017-10-17 UTC**; the most recent article year in the full `Relevant papers` sheet is **2015** (170 bibliographic rows). Hence a **2018** paper was not eligible for inclusion in this particular saved historical snapshot. This is a file-metadata statement, not proof of when the entire Hi-K website was launched. Reproduce with `python3 scripts/check_workbook_snapshot.py --xlsx ORIGINAL.xlsx`.

**WORKBOOK:** the 2003 Lennon *Oikos* study is original row **94 / Questioned**; 2007 Dzialowski *Biological Invasions* is row **56 / Supported**. **Petruzzella (2018) has no expert-code field**; we must not invent `Supported`. These historical codes describe expert article annotations, not proven causal effects or our evidentiary classification. Confirmed three original DOIs, year, author order and journal via Crossref and actual final PDFs:
- [Lennon, Smith & Dzialowski (2003)](https://doi.org/10.1034/j.1600-0706.2003.12260.x), **Oikos 103:191–203**, [PDF](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf).
- [Dzialowski, Lennon & Smith (2007)](https://doi.org/10.1007/s10530-006-9030-8), **Biological Invasions 9:257–267**, [PDF](https://lennonlab.github.io/assets/publications/Dzialowski_etal_2007.pdf).
- [Petruzzella et al. (2018)](https://doi.org/10.3389/fpls.2018.00134), **Frontiers in Plant Science 9:134**, [PDF](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf).

## Pass 2 — Experimental-unit and design challenge

| Paper | Independent allocation units / intervention | Invasion outcome and observational window | Causal identification / ecological transfer |
| --- | --- | --- | --- |
| **Lennon (2003)** | **24** 300-L indoor Kansas tanks: 3 nutrient levels × 8 tanks, **4 inoculated tanks per level**; **100 gravid exotic Daphnia per inoculated tank**, 12 native-only reference tanks. | Six-week sampling, invader **detected/not detected** by 6.4-L samples in weeks 1–5 and a larger 64-L destructive sample in week 6; source explicitly warns nondetection can mean low abundance rather than true extinction (original printed **pp. 192–193**, Methods). | Nutrient dose manipulated. Random allocation is described for the invader within each nutrient level. Shannon diversity, biomass, Chydorus dominance and Daphnia detection are jointly observed and may temporally influence one another. High diversity in invaded tanks challenges a naive association but does not identify the causal effect of richness. |
| **Dzialowski (2007)** | **24** 300-L indoor Kansas tanks: 3 native food-web regimes × 2 phosphorus regimes × 4 replicates; **15 exotic Daphnia adults per tank**. Microzooplankton remains in "low zooplankton" filtered water; full-native treatments add a natural mixed assemblage. | Four weeks; final invader density **strictly greater than 0.05 individuals/L**, its initial release density, defines successful establishment; extra final **75 L** sampling improves rare-organism detection (printed **pp. 259–261**, Methods/Results). | Food-web depletion changes **native richness AND biomass AND species identity**, no isolating them by experimental contrast. Predator manipulations and nutrients fail to explain establishment under these conditions. |
| **Petruzzella (2018)** | **72** 10-L Netherlands greenhouse mesocosms: 12 specific native-assemblage treatments × 6 blocks/tanks; eight native shoots per planted container; after 2 weeks native establishment, 2 floating **Lagarosiphon major fragments per tank** were introduced. | Eight-week invasion phase; binary colonization **at least one fragment rooted in sediment per tank**, then conditional root biomass, shoot dry mass and relative growth rate (printed **pp. 3–5** Methods/Results). | Richness/composition treatments **unbalanced**: 0 species 1 composition ×6; 1 species 4×6; 2 species 6×6; 4 species 1×6. Richness four has a single unique assemblage, so cannot be treated as independent replication of many possible four-species communities. Tank, **not fragment**, is the experimental unit. |

**Scientific constraint:** all three papers investigate an introduced species interacting with native biota, but *detection*, *persisting above release density*, and *rooting plus biomass growth* are distinct operational outcomes. That difference alone does **not** prove a change in a hypothesis's meaning. Their biological settings and target mechanisms also differ, and **none** delivers a universally identified `do(native_species_richness)` effect while holding biomass, identity and other mechanisms invariant.

## Pass 3 — Numerical hostile checks (published observations vs derived diagnostics)

### Petruzzella (2018): the zero-native-species category matters

**SOURCE:** Results printed **p. 5**, Table 1 printed **p. 3**, Figs. 1–2 printed **p. 6**. The authors reported **4/6** bare-sediment tanks versus **5/66** native-planted tanks with invader roots attached to the substrate; their Fisher test reports an odds ratio of about **0.045** and **p=0.002**. Their richness-linked mixed-model Figure 1A reports `χ²=9.25, p=0.002`. The model includes **0 native species**.

**DERIVED:** using the original treatment descriptions (Utricularia alone **50%**, U with Potamogeton or Ceratophyllum **16.7%** each) and the authors' 5 total planted successes, reconstructed rooting events per native-richness category are:

| Native species per mesocosm | Success / containers | Observed rooting frequency | Wilson 95% interval (descriptive) |
| --- | --- | --- | --- |
| 0, bare sediment | **4/6** | **66.7%** | **30.0–90.3%** |
| 1 native | **3/24** | **12.5%** | **4.3–31.0%** |
| 2 natives | **2/36** | **5.6%** | **1.5–18.1%** |
| 4 natives | **0/6** | **0%** | **0–39.0%** |

**DERIVED** from these paper-printed summary counts:
- **Bare vs any native:** risk difference in observed tank-rooting **+59.1 percentage points**, Fisher two-sided **p=0.001626**, compatible with source's rounded p=0.002. It does not recover the source's mixed-model richness coefficient.
- **Among native-planted tanks only:** **3/24** one-native tanks vs **2/42** tanks with two or four natives; post-hoc, unblocked Fisher two-sided **p=0.344876**. A simple exact conditional downward-richness-score test gives one-sided **p=0.190240**. Both ignore blocks, native species identities and composition: *they are sensitivity diagnostics, not a legitimate replacement for the original GLMM*.
- The trend with zero species included may therefore be driven substantially by **bare vs any native presence** and **which species** survived, not an isolated biodiversity-count gradient in established native communities. This does **not** prove the original authors' models or mechanistic discussion wrong. No raw 72-tank data or adjusted GLMM has been reproduced.
- Source discussion printed **p. 7** notes selection of productive rooted species and the decline of **Utricularia vulgaris**; many planted-tank roots occurred specifically in U-containing conditions. Native identity, health and biomass are plausible alternatives to a simple "species count causes resistance" mechanism.

**Reproducibility:** `data/petruzzella2018_treatments.csv` labels directly reported and derived per-assemblage counts, and `python3 scripts/audit_petruzzella_colonization.py` checks all 12 treatments, totals, Wilson intervals, Fisher tests and sensitivity assumptions. The detailed treatment counts are **reconstructed from article totals/percentages, not raw experimental observations**.

### Dzialowski (2007): community-level binary effect, not a richness-only effect

**SOURCE:** original Results printed **p. 261**, Table 1, reports **4 of 8** depleted-native-tank establishments vs **none of 16** native-enriched/predator tanks; exactly **2** successes occurred at each low/high nutrient level within the depleted group. Original food-web comparison was `G²=10.52, p=0.005`, with nutrient `G²=0.02, p=1.0`.

**DERIVED:** pooled descriptively by native food-web presence, establishment = **50% vs 0%** (absolute difference **50 percentage points**). A **different** exact 2×2 Fisher test computed from those printed totals gives **p=0.006588**; do **not** describe it as a replication of the published multi-factor G² contingency test. With 8 versus 16 independent tanks, intervals remain broad, and this result does not separately identify a richness intervention. Discussion printed **p. 264** explicitly questions whether native diversity or biomass drove resistance.

### Lennon (2003): an observed pattern and a non-significant predictor

**SOURCE:** Nutrient supply, not diversity, was assigned. Native diversity was a Shannon index calculated from biomass data. Daphnia **detection was imperfect** (with changing water sample volumes across weeks); paper Methods p. 193 explicitly describes presence inference when a later sample detects an individual. The GEE terms included Shannon diversity only **marginally at p=0.065** (original printed p. 197), not proof of independent diversity effects. Source abstract and discussion report *more detected invader occurrence in lower-nutrient, lower-biomass, more diverse tanks*, and propose **Chydorus** dominance as a rival mechanism. Hence current evidence is **neutral for a causal richness-only effect**, despite challenging a naive negative richness–invasion association.

## Pass 4 — Rival primary studies and larger scientific context

| Outside candidate or synthesis | Original record and review depth | What could falsify/qualify our interpretation? | Selection decision |
| --- | --- | --- | --- |
| **Sperfeld et al. (2010)**, [DOI 10.1007/s00442-010-1594-4](https://doi.org/10.1007/s00442-010-1594-4), Oecologia 163:997–1010 | **WORKBOOK row 144 / Undecided**; bibliographic record and original published abstract checked via PubMed/Uni Potsdam. The published final full article was **not accessible to the verification host**. A thesis chapter with prepublication "submitted" status cannot be substituted silently for the final published journal text. | Under controlled freshwater phytoplankton conditions, authors' reported abstract associates invasion with **herbivory, productivity and resident/invader traits rather than richness**. This is the closest rival to richness-specific interpretation, but needs full final-paper figures and Methods before becoming one of the three. | **Reserve, source-access HOLD**. No primary-article full-paper validation claimed. |
| **Taylor & Duggan (2012)**, [DOI 10.1007/s10530-011-0063-2](https://doi.org/10.1007/s10530-011-0063-2), Biological Invasions 14:307–322 | **WORKBOOK row 158 / Supported**; University of Waikato original journal metadata/abstract checked. Paper evaluates **20 outdoor 1,400-L tanks**, sediment egg-bank seeding, 12-month community development, then seven species introductions and three-month monitoring. Repository publication item does **not** expose the paper's original full-text PDF; a related 2010 master's thesis is a separate artifact. | A larger outdoor study could test community-development and species-identity aspects; seeded sediment changes **more than just richness**. Potentially better realism than indoor lab but no exact result tables/figures verified. | **Reserve, source-access HOLD**. No asserted per-species effect without journal text. |
| **Alofs & Jackson (2014)**, [DOI 10.1890/14-0060.1](https://doi.org/10.1890/14-0060.1), Ecology 95:3259–3270 | **CONTEXT only:** published meta-analysis abstract checked; the secondary article is not one of the three primary experimental papers. It reports **consumptive resistance stronger than competitive resistance in freshwater** and substantial context dependence, with few qualifying studies. | Limits generalization from the two zooplankton/plant studies dominated by community structure or competitive interpretations. Consumption and predators should be considered in alternative causal explanations; no single universal mechanism. | **Contextual rival, not a fourth primary study.** |

**Why retain the current three?** Lennon (2003) is a documented expert-coded challenge to a simple biotic-resistance association, Dzialowski (2007) gives a crisp bounded **native food-web** contrast and explicit population-establishment threshold, and Petruzzella (2018) adds independent authors/taxa, manipulated richness/identity and a completely accessible final published original PDF. Two plankton papers share the same invasive Daphnia and overlapping authors, so not three fully independent ecological replications. Other alternatives may improve the trio if their original published full text becomes available. The selection is a **source-quality decision**, not a claim that the full literature is exhausted.

## Pass 5 — Claim semantics, counterfactuals and adversarial decision

**Canonical proposition:** `Higher native biodiversity → greater resistance to non-native species`. In the three studies, the closest testable estimands are substantially different:

1. **Lennon:** `nutrient addition → introduced Daphnia detection and community dynamics`. Diversity is an observed correlational mediator/covariate. **Does not identify** the canonical intervention.
2. **Dzialowski:** `native food-web depleted vs restored → Daphnia population increase after release`. Effect of food-web **package** is experimentally bounded; biodiversity count cannot be separated from resident biomass or taxon identity.
3. **Petruzzella:** `pre-established planted assemblage → fragment rooted by eight weeks / invader growth`. Richness, rooted functional identity, initial shoot count substitution and native vigor jointly characterize the treatment. Binary evidence for **plant presence** is strong; unblocked within-planted richness diagnostic is weak and imprecise.

**Measurement differences** are how the same underlying concept maps to observations (Shannon vs species count; sampling detection vs threshold persistence vs rooted fragments; biomass vs population density). **Interpretation differences** arise when the main proposed mechanism or proposition shifts (nutrient supply, whole native food-web biomass/structure, rooted plant composition and limiting similarity). We should not state that any different success endpoint *automatically* changes the meaning of the original hypothesis.

**Red-team challenge:** what observation could overturn our restrained synthesis?
- Experimental communities with **same native biomass and species identity held comparable across richness** plus consistent invader propagule pressure, randomized treatments, and sufficient power could isolate a richer-component effect; none of the three does so fully.
- Access to the **original 72 Petruzzella per-tank observations** would allow a properly blocked, identity-aware re-fit of colonization models with/without the zero-richness group, and a robustness evaluation against a plant-presence-only model. Published aggregate exact tests **cannot** replace this.
- Native *Chydorus* composition and time-indexed plankton variables from Lennon could test whether a particular competitor, or nutrient-driven habitat, outpredicts diversity while avoiding post-invasion measurement leakage; those raw longitudinal measurements are not available here.
- Larger cross-season, in situ replicated freshwater interventions would test whether indoor/greenhouse findings extrapolate across habitats; the contextual meta-analysis gives reason **not to assume** simple generalization.

**Verdict:** **Qualified, conditional scientific content usable for a source-traceable interactive comparison.** No global richness-only causal effect has been established, no paper statistically reproduced from raw observational units, and no external independent reviewer completed an audit. The technical release PASS and employer/application submission are *separate* gates. **Final email NOT SENT.**

### Original sources and reproducible checks

- Lennon PDF: https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf (pp. 192–193, 196–199).
- Dzialowski PDF: https://lennonlab.github.io/assets/publications/Dzialowski_etal_2007.pdf (pp. 259–261, 264).
- Petruzzella PDF: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf (printed pp. 3–8, Table 1, Figs. 1–5).
- Hypothesis and workbook: https://v2020.hi-knowledge.org/invasion-biology/ ; https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx .
- Outside study records: https://pubmed.ncbi.nlm.nih.gov/20213148/ ; https://researchcommons.waikato.ac.nz/entities/publication/edee45a9-376f-4172-9ace-59fef236e6ee ; https://doi.org/10.1890/14-0060.1 .

```sh
python3 scripts/audit_petruzzella_colonization.py
python3 scripts/audit_gu2014_site_summaries.py
python3 scripts/check_evidence.py
python3 scripts/check_source_pins.py --pdf-dir /path/to/three-original-pdfs
python3 scripts/check_workbook_snapshot.py --xlsx /path/to/original-Hi-K_Biotic_resistance.xlsx
```

The test outputs establish **mechanical reproducibility of supplied counts/pins**, not independent verification of causal claims or the original authors' model fits.
