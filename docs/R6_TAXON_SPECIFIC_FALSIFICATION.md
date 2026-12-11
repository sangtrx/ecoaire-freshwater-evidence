# R6 — Taxon-specific falsification of a pooled biotic-resistance claim

**R7 addendum:** [original-data two-part outcome audit](R7_TWO_PART_OUTCOME_VALIDITY.md) separates positive final biomass from mean biomass among the final-positive tanks; `Y=0` at final harvest cannot prove initial establishment failed, and conditional means do not identify causal growth effects.

**TIB EcoAIRE Ref. 44/2026 | 12 December 2026 (ICT).** This is **internal source-based research**, not an independent qualified scientific review. It **does not change** the three papers in the public H/O/C/E application (Lennon 2003, Dzialowski 2007, Petruzzella 2018), or its one-page methodology.

## Decision

The original Calvo et al. (2025) dataset permits a stronger **outcome-definition sensitivity analysis** than R5 performed. The data column `Inv_DW_m2` is the *sum of three deliberately introduced Typha colonizers*, not a strictly non-native biomass endpoint: two taxa are *Typha angustifolia* (non-native invasive) and *T. × glauca* (invasive hybrid), while the third, *T. latifolia*, is **native**. The article's [publisher abstract](https://doi.org/10.1002/eap.70029) explicitly distinguishes their status. The original taxon-code mapping `TYAN / TYGL / TYLA` is inferred from those species' unambiguous abbreviations and the three coded taxon records per tank; no separate deposited codebook was found. R5 correctly warned about native inclusion, but the per-taxon numerical consequences were not computed then.

**Key falsification at the highest tested nitrogen input (UMBS, N=45 g N m⁻² year⁻¹):** the apparent total-colonizer *resident-minus-bare* sign reversal **+123.795 g/m²** decomposes into `TYAN −157.091` plus `TYGL +157.620` plus **native `TYLA +123.266`**. The two non-native/hybrid taxa together differ by only **+0.529 g/m²**. A naive narrative that "invader biomass increases with resident plants at high N" would be **misleading** when applied to this aggregate: the net positive total is almost entirely the native component, while the non-native and hybrid components nearly cancel. This is **2 tanks per resident condition at this N level** and an after-the-fact decomposition; not evidence of a stable reversal or a zero effect.

## Authoritative original sources

| Source | Exact location and integrity | Research-use limitation |
| --- | --- | --- |
| **Calvo, Elgersma, Goldberg, Currie, Batzer & Martina (2025)**, *Biotic resistance across a nutrient gradient in experimental wetland mesocosms*, *Ecological Applications* 35(4):e70029 | [Publisher original abstract](https://esajournals.onlinelibrary.wiley.com/doi/10.1002/eap.70029), [PubMed ID 40462286](https://pubmed.ncbi.nlm.nih.gov/40462286/), DOI `10.1002/eap.70029` | Authors describe two sites, five growing seasons, 12 nitrogen levels, native residents present/absent, and taxon-specific competition/colonization. **Full publisher final PDF, figures and mixed-model code not accessible** during this check. Do **not** claim independent replication of journal analyses. |
| **Calvo Rocca (2025) deposited experiment data**, Zenodo DOI `10.5281/zenodo.14983664` | [Immutable released ZIP](https://doi.org/10.5281/zenodo.14983664), 57,283 bytes, SHA-256 `99412e87dabe15de23a5539c3e96755cfc5f42e1f9d66d4b4bb48321580e3643`; Zenodo MD5 `f7e218f2f8d01aef66c11bf53b4c1d18`. Nested XLSX SHA `d65095e54852d27175996b944143c63e1bf0ddc0b64d4f6d6462241259f3f32b` (tank) and `b548b141eeb39968e08f3762f9d5eabe8706e984a2bbbdb8a80f78b075e822c0` (taxon). | 96 tank-level observations and 288 **repeated-by-tank** taxon records, not 288 experimental replicates. Only final biomass is available; five-season trajectories, randomization protocol and inferential uncertainties are **not** reproduced. Original ZIP is not committed or redistributed. |

## Data/unit contract and competing estimands

**Design verified from complete original XLSX:**
- `2 sites × 12 nitrogen levels × 2 resident conditions × 2 tanks per condition = 96 independent containers`, with three taxon measurements per container.
- At each container `Inv_DW_m2 = TYAN + TYGL + TYLA` to <1e-5 g/m², plus original `Inv_Nat_DW_m2 = Inv_DW_m2 + Nat_DW_m2` and `Total_DW_m2 = Inv_Nat_DW_m2 + Litter_Stdead_m2`. All 96 rows reconcile exactly.
- **Primary R5 aggregate response:** mean **all-three introduced colonizers** biomass per site/resident treatment; includes a native taxon.
- **R6 alternative response:** mean **non-native invasive + invasive hybrid** introduced-colonizer biomass (`TYAN + TYGL`), **without** `TYLA`; additionally report each taxon individually. It is a better-aligned non-native/hybrid *outcome sensitivity check*, **not** a pure richness manipulation or a new estimand endorsed by the authors.

Published study calls `Typha angustifolia` non-native and invasive; `Typha × glauca` an invasive hybrid; `Typha latifolia` native. The two species-category groupings should not be assumed equivalent in all biogeographic regions. Status here is the article's own geographic context.

## Direct computed results (no p-values or unverified model fit)

Means and ratio-of-group-means computed from deposited source XLSX, separately by site (24 tanks in each resident condition, balanced across 12 nitrogen treatments). Biomass is final dry weight in g/m².

| Source response | ESGR bare → resident (mean g/m²) | ESGR relative mean reduction | UMBS bare → resident (mean g/m²) | UMBS relative mean reduction |
| --- | ---: | ---: | ---: | ---: |
| All three introduced colonizers (`TYAN+TYGL+TYLA`) | 499.567 → 26.629 | **94.67%** | 1100.707 → 324.920 | **70.48%** |
| **Non-native + invasive hybrid (`TYAN+TYGL`)** | **277.287 → 6.417** | **97.69%** | **828.155 → 244.715** | **70.45%** |
| Non-native `TYAN` alone | 54.065 → 0.125 | **99.77%** | 222.203 → 15.085 | **93.21%** |
| Invasive hybrid `TYGL` alone | 223.222 → 6.292 | **97.18%** | 605.952 → 229.630 | **62.10%** |
| **Native introduced `TYLA`** | 222.279 → 20.212 | **90.91%** | 272.552 → 80.205 | **70.57%** |

The fact that **even the native introduced colonizer was suppressed** by pre-established residents at both sites is consistent with a broad resident-community competition or priority effect, **not proof** of a mechanism specific to excluding non-natives. Identifying competition, space preemption, nutrient mediation, density dependence or their causal fractions requires further interventions. A native introduced colonizer is **not** the pre-established resident vegetation treatment.

### The high-nitrogen counterexample (original site code `UMBS`)

At N=45 g N m⁻² yr⁻¹ (the maximum among 12 distinct assigned levels), calculate the resident-minus-no-resident *mean* from **2 resident and 2 bare tanks**:

| Original colonizer-code endpoint | Difference (g/m²) |
| --- | ---: |
| `TYAN`, non-native | **−157.091** |
| `TYGL`, invasive hybrid | **+157.620** |
| `TYLA`, introduced **native** | **+123.266** |
| **Non-native + hybrid (TYAN + TYGL)** | **+0.529** |
| **All three (original column Inv_DW_m2)** | **+123.795** |

**Cross-foot identity tested:** sum of original three taxon differences equals the difference calculated directly from the original tank-level `Inv_DW_m2` column, tolerance <1e-6. This shows numerically that the R5 aggregate high-N sign exception should **never** be summarized as uniform enhancement of non-native establishment or a nitrogen threshold.

At this same N level, the **hybrid alone rises** and **non-native T. angustifolia falls**; the pooled invasive/hybrid difference is an **almost perfect arithmetic cancellation**. Do not translate pooled null-like differences into no interaction or species equality, and do not perform eight hypothesis tests on tiny post-hoc cells.

### Leave-one-nitrogen-level-out falsification

Because nitrogen levels are **fixed treatment levels**, not a random survey sample, we omit each of the twelve levels in turn and recompute the ratio of mean resident biomass to mean bare biomass, equally weighted over the eleven retained levels. These are **deterministic robustness ranges**, **not confidence intervals**, and cannot measure uncertainty from only two replicate tanks per site×N×condition:

| Site × taxon group | Resident mean lower at how many N strata? | Original 12-level relative reduction | 11-level leave-one-N-out range |
| --- | ---: | ---: | ---: |
| ESGR, non-native + hybrid | **12/12** | **97.69%** | **97.24–99.70%** |
| UMBS, non-native + hybrid | **11/12** | **70.45%** | **67.31–83.34%** |
| UMBS, `TYAN` | **12/12** | **93.21%** | **92.40–95.82%** |
| UMBS, `TYGL` | **11/12** | **62.10%** | **57.38–78.26%** |

Removing N=45 specifically increases the UMBS combined non-native/hybrid reduction from **70.45% to 83.34%**, illustrating substantial **magnitude sensitivity** to that high-N stratum. The direction stays the same in all twelve leave-one-out versions, but this is **not statistical evidence that site interactions or future wetlands behave identically**.

## Hostile scientific review

- **P0/measurement:** `Inv_DW_m2` is a deliberately **pooled** added-colonizer outcome. Misstating it as exclusively exotic invasive biomass changes interpretation. Correct by reporting native and non-native/hybrid decomposition transparently.
- **P1/species coding:** Code-to-name mapping is inferred from source abbreviations and the original publisher's status terms. A standalone codebook explaining every spreadsheet variable was not recovered. If contradictory definitions emerge in the original Appendix S1 or full Methods, **the source crosswalk must be revisited** before using the taxon-specific narrative in a primary-paper replacement.
- **P1/inference:** Mean reductions are ratio-of-group means, *not* mean individual container causal effects and not fitted model coefficients. Lack of a site-specific confidence interval or verified random-assignment mechanism prevents strong generalization or an independent causal interaction claim.
- **P1/design:** 96 containers; **do not** treat 288 nested species records as separate experimental replicates, or report repeated post-hoc nitrogen tests as if pre-specified. Separate species responses, resident vegetation and nitrogen cannot be combined into a single scalar `biotic resistance` estimand without additional assumptions.
- **P1/relevance:** Calvo manipulates resident *presence*, nitrogen and site context, **not native richness**. Even beautiful original data cannot answer `do(native_species_richness)` independently. Retain its role as a contextual falsification check rather than a fourth selected case.
- **P1/original-paper access:** Final Calvo publisher PDF and original model code are not verified; the [publisher abstract](https://esajournals.onlinelibrary.wiley.com/doi/10.1002/eap.70029) and [original deposited source dataset](https://doi.org/10.5281/zenodo.14983664) are verified; this internal secondary computation is **not the paper's published statistical result**.
- **P2/candidate policy:** Sperfeld et al. (2010) and Taylor & Duggan (2012) original final full journal PDFs are still not obtained for figure/table checking. Their abstracts are insufficient for replacing any of the three chosen full-paper-verified H/O/C/E studies.

**Research decision:** The revised taxon-level analysis is a valuable **negative control on outcome definition and pooling**, not a claim that competition alone explains every result. The credible contribution to the TIB screening is explicit awareness of **construct validity, mixed biological status, unit of replication and alternative ecological mechanisms**. Do not clutter the public three-case explorer with this additional study.

## Exact reproducibility

```sh
# Original 57,283-byte ZIP from Zenodo DOI 10.5281/zenodo.14983664
python3 scripts/audit_calvo2025_context.py --zenodo-zip /path/to/Calvo_2025_original.zip
python3 scripts/check_evidence.py
python3 scripts/check_source_pins.py --pdf-dir /path/to/three-original-selected-PDFs \
  --supplementary-pdf /path/to/Petruzzella_Data_Sheet_1.PDF
```

The source script uses only Python standard library; checks original ZIP/XLSX hashes, all 96 tank identity joins, 288 nested taxon rows and source accounting relationships, then prints both aggregate and source-taxonomy-aware stratified contrasts. **No source workbook modified, no ungrounded p-values added, no paid service or GitHub Actions used.** This is an original-computation QA receipt, not independent ecological peer review. Screening email remains **NOT SENT** pending applicant approval.
