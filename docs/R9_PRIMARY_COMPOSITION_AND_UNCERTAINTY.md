# R9 | What does the Petruzzella (2018) experiment actually identify?

> **Interpretation of the archived calculations.** Page 5 reports 16.7% for PU or CU. This analysis assigns one event to each pair. Reading that rate as pooled also permits 2–0 or 0–2. All readings leave two events among pairs and zero in the four-species treatment. The exploratory contrast by rooted-native presence depends on this split because PU contains a rooted native and CU does not. Treat its reported 1/48 versus 4/18 and associated test as conditional on the 1–1 allocation. See the [current study notes](RESEARCH.md).

**EcoAIRE Ref. 44/2026 · 12 December 2026 (ICT).** This is an internal critical research note—not an independent scientific review or a replication from raw tank-level measurements. Scope: the **already selected** Petruzzella et al. (2018) paper, with direct visual reading of its original Table 1 (printed p.3) and Results/Table 2 (printed p.5), checksum verification, and auditable calculations from the **published counts**. We do **not** add another study or grow the web application beyond a concise H/O/C/E correction.

## Decision

**Retain Lennon (2003), Dzialowski (2007), Petruzzella (2018) as the three paper-level H/O/C/E comparisons.** Petruzzella provides strong evidence for a **native vegetation presence / assemblage treatment** contrast in short-term substrate-attached colonization; the observed results, the design's composition structure and the authors' separate root-formation mixed model do **not** justify a universal causal estimate of **native species richness alone**. The five attached-colonization events among native-planted tanks were all in **Utricularia vulgaris-containing** treatments—a precise, independently checked **source-count reconstruction**, not a tank-level dataset or a finding of uniquely causal facilitation by U.

## 1. Immutable original source and exact empirical unit

Petruzzella, A., Manschot, J., van Leeuwen, C.H.A., Grutters, B.M.C., & Bakker, E.S. (2018), *Mechanisms of Invasion Resistance of Aquatic Plant Communities*, **Frontiers in Plant Science 9:134**, DOI [10.3389/fpls.2018.00134](https://doi.org/10.3389/fpls.2018.00134); [original publisher PDF](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf), **11 physical pages, SHA-256 `040d0b6e491dc700a1f53ee16345f00ab85f6be80d1f3956907c5024397cfd87`**. Original Table 1 **p.3**, colonization outcome definition **p.4**, Results and source Fisher test **p.5**, original Figure 1 root presence/formation **p.6**. Source PDF p.3 and p.5 were **directly visually inspected**, with original binary SHA verified before computing. The publisher source is publicly available, but not redistributed here.

**One independent experimental unit = 10-L greenhouse mesocosm/tank**, rather than a native shoot or either of the two added 15-cm *Lagarosiphon major* fragments per tank. Native plants grew for ~2 weeks, then invader fragments were added for ~8 weeks. The 72 mesocosms represent **12 distinct combinations × 6 tank replicates in a six-block design**. Any pooled simple Fisher comparison ignores the assignment's block structure; the authors use block-adjusted mixed models for **other invader outcome variables**.

**Different measured response variables must stay separate:** "successful colonization" means **one or more invader fragments rooted into sediment** (Methods p.4). Figure 1A separately fits a binomial mixed model for **root presence/formation** (`χ²=9.25,p=.002` printed in chart), which can occur before sediment attachment (Supplementary Figure 2). The source paper does not furnish raw tank-by-block observations needed to make these two binary endpoints identical. R9 counts concern **attached colonization only**. Never interpret a test of one to reject the source GLMM for the other.

## 2. The 12 assemblages are not a balanced richness-by-functional-group factorial

| Initial native richness | Unique compositions in original Table 1 | Tank replicates | Sediment-attached colonizations |
| --- | ---: | ---: | ---: |
| 0 species (bare) | 1 | 6 | **4/6** |
| 1 species | 4 | 24 | **3/24** |
| 2 species | 6 | 36 | **2/36** |
| 4 species | **1** | **6** | **0/6** |

The original experiment uses **all four monocultures and all six two-species pairs**, plus one four-species combination; it omits all three-species combinations. The **six** four-species tanks are replicate measurements of **one** assemblage composition, not six sampled compositions. Assignment to richness 4 therefore **also determines the exact species set**. The authors correctly describe a block design and discuss functional identity, but a generic “4 richness levels × 3 functional groups” shorthand should **not** be interpreted as a complete, statistically orthogonal factorial grid. Native shoot density was fixed at eight shoots/tank in planted conditions, but biomass, species identity, functional traits and in vivo vigor were not held fixed across species-count treatments.

## 3. The strongest source-supported contrast, with uncertainty

Original Results p.5: **4/6 bare** versus **5/66 planted** tanks had roots attached into the sediment. The paper reports **Fisher p=.002** (rounded) and an odds ratio `0.045` for native treatment. Independent **two-sided exact** test on the published 2×2 counts gives `p=.001626355` (matches source after rounding). The bare-minus-planted risk difference is **+0.590909** = **+59.1 percentage points**. A **95% Newcombe–Wilson** score interval for the **difference between two binomial proportions** is **[+0.213439, +0.831341]**, i.e., 21.3–83.1 percentage points. This is a model-based interval for a collapsed descriptive contrast, **not** a blocked/cluster-adjusted effect, model re-fit or generic ecological transport interval. The six bare control tanks are **very few**, hence the interval is wide.

**Do not say “zero attached colonizations at richness 4 proves complete resistance.”** The one four-species assemblage produced 0/6 observed attachments, with a **95% Wilson upper bound ≈39.0%** for the proportion in hypothetical repeated comparable tanks (independent-binomial model). The experiment does not span many possible four-species communities or whole lakes.

## 4. Identity-specific source reconstruction: all five planted successes included U

The native species abbreviations in Table 1 are **M**=*Myriophyllum spicatum* (rooted), **P**=*Potamogeton perfoliatus* (rooted), **C**=*Ceratophyllum demersum* (non-rooted), and **U**=*Utricularia vulgaris* (non-rooted).

- **U alone**: 3 of 6 native-planted tanks attached (`50%` as printed in Results).
- **C+U and P+U**: 1 of 6 each (`16.7%` apiece).
- **M+U**: 0 of 6 (source explicitly notes no colonization).
- The original paper's **total native-planted successes is only 5**. Since `3 + 1 + 1 = 5`, **all remaining eight native-planted treatment compositions must have 0 attached colonizations**, including the four-species treatment. This relies on the published totals, not access to original individual-bucket rows.

Compositions **with U** (5 distinct assemblages, 30 tanks): **5/30** attachments. Planted compositions **without U** (6 assemblages, 36 tanks): **0/36**. Exploratory, unblocked two-sided Fisher `p=.015946`. Grouped by whether there is **any rooted native species** (M/P): **1/48** when rooted present versus **4/18** with only non-rooted plants, exploratory Fisher `p=.017394`. All comparisons share the same sparse five successes and were formulated after seeing data. **Do NOT interpret as two independently confirmed p-values**, uniquely causal effects of U, or a correction of the authors' GLMM; multiple contrasts and substantial composition confounding prevent that.

For **attached colonization within native planting**, richness 1: **3/24** versus richness 2–4: **2/42**, exploratory unblocked Fisher `p=.344876`. The authors' **different Figure 1A root-formation GLMM** can find a richness signal without logical contradiction. In fact, species composition, U vigor (authors reported it began dying), and rooted functional identity are plausible alternative explanations. The experiment is **not** evidence that native vegetation *never* protects against invaders or that the authors' root-formation result is “wrong”.

## 5. What to say in the applicant-facing H/O/C/E

**Hypothesis (H):** Native vegetation and functionally similar rooted competitors may impede invader establishment; richness may raise resistance through complementarity and/or selection.

**Operationalization (O):** 12 native assemblages (0/1/2/4 species, 1/4/6/1 compositions), 6 mesocosms each, two invader fragments per mesocosm. Sediment attachment vs any root formation and conditional growth are different endpoints.

**Context (C):** short Netherlands greenhouse freshwater macrophyte mesocosms, functional rooted/non-rooted design with U decline, six blocks; site and species-specific transfer limits.

**Evidence (E):** Strong bare-vs-any-native attachment difference with broad interval, five planted attachments all in U-containing groups, and selection-related native overyielding. **This supports context-bound native community resistance, not an isolated richness causal effect**.

**Comparison with other primary papers:** Lennon manipulates nutrients and observes invader detection with richness as a correlated feature; Dzialowski manipulates native food-web structure and uses a final-density establishment threshold. The outcome units and exposure mechanisms are not shared, so it is misleading to combine these as “three replications of a single effect size”.

## Verification and hold gates

The existing [source-count audit](../scripts/audit_petruzzella_colonization.py) now has an **optional exact-original-PDF gate** (`--original-pdf ...`) that checks source SHA-256, the original Table 1 and Results pages, exact per-composition counts, group sums, 2×2 Fisher and Newcombe interval, and keeps the explicit root-endpoint separation. Original source text is extracted with a layout-preserving mode for Table 1 and a line-order mode for Results because two-column layout otherwise interleaves numbers; page **images were also visually inspected independently**. The source CSV represents **derived group counts** from the published article, not an original raw mesocosm data export.

**Scientific confidence:** high in counts and table/design reconstruction; moderate in the bounded descriptive association because group sizes are very small; **NOT identified** for richness-only, U-only, physical blocking or nutrient-mediated causal effects. **Independent qualified ecological reviewer NOT RUN**, no original tank-by-block data, no publisher-authored raw mixed-model reproduction, and **TIB email NOT SENT** without applicant approval.
