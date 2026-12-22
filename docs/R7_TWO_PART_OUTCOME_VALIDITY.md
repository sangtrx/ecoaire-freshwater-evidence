# R7 — The final-presence / positive-biomass distinction in freshwater biotic resistance

**TIB EcoAIRE Ref. 44/2026 — 12 December 2026 (ICT).** This is an internally performed, source-grounded scientific stress test, **not independent ecological peer review** and **not** a replication of the authors' fitted statistical model. The public H/O/C/E study trio and submission methodology remain unchanged.

## Decision

**Retain the public three-paper comparison**: Lennon et al. (2003), Dzialowski et al. (2007), and Petruzzella et al. (2018). The genuinely new finding is a **two-part observable-outcome sensitivity check** from separately archived Calvo et al. (2025) wetland mesocosm measurements. A site with few containers retaining introduced non-native/hybrid biomass at the final harvest is **not automatically demonstrating stronger failure of initial establishment** than a site with smaller biomass among many final-positive containers. The data contain **final dry biomass**, not longitudinal taxon-specific arrival, survival, disappearance or measurement detection trajectories. These must not be conflated.

## 1. Provenance and search gates

**External original data directly analyzed.** [Calvo Rocca (2025) Zenodo DOI 10.5281/zenodo.14983664](https://doi.org/10.5281/zenodo.14983664), source-released ZIP size **57,283 B**, SHA-256 `99412e87dabe15de23a5539c3e96755cfc5f42e1f9d66d4b4bb48321580e3643`. Original tank-level (96 tanks) and taxon-level (288 nested rows) Excel workbooks remain unmodified and are **not** redistributed. Code checks both XLSX hashes and 96 identities linking the three introduced taxa and published biomass accounting columns. All groups are balanced: **2 sites × 12 assigned nitrogen levels × 2 pre-existing resident conditions × 2 tank replicates**.

**Publisher taxonomic status:** [Calvo et al. (2025), *Ecological Applications* 35:e70029, DOI 10.1002/eap.70029](https://doi.org/10.1002/eap.70029) identifies *Typha angustifolia* as non-native invasive (`TYAN` in workbook), *T. × glauca* as invasive hybrid (`TYGL`), and *T. latifolia* as native (`TYLA`). The workbook's `Inv_DW_m2` is the **sum of all three introduced colonizers**, including the native; it is not solely exotic biomass. Short code-to-species mapping follows clear original abbreviations plus publisher abstract; a deposited complete variable-level data dictionary was **not** located.

**Full paper access frontier rechecked this round:** OpenAlex and Semantic Scholar identify **Sperfeld et al. (2010)** (DOI `10.1007/s00442-010-1594-4`) and **Taylor & Duggan (2012)** (DOI `10.1007/s10530-011-0063-2`) as **closed/no open full-text PDF** at indexed locations. Springer PDF URLs returned HTML/access-control responses, not PDFs. The separate Taylor **2010 MSc thesis is original full text**, but must not substitute for the **2012 final published paper** (published abstract month-12 richness 3.8, thesis says 4.6). Calvo (2025) has an **indexed institutional manuscript** [University of Michigan DeepBlue](https://deepblue.lib.umich.edu/bitstreams/556416d4-e149-4245-8736-2452a395ea9a/download), but that host returned HTTP **403** to the authorized verification runtime; consequently its full Methods, Table, Appendices and model code remain **UNVERIFIED**. Do not label indexed URL metadata or the abstract as a reviewed final PDF. No unauthorized access method or PDF mirroring was used.

## 2. New observable split: final positivity versus conditional biomass

**Unit:** one tank with a final combined dry-mass outcome `Y = TYAN_DW_m2 + TYGL_DW_m2` (g/m²). Two taxon rows per tank are summed **before** computing any prevalence or group means; 288 taxon rows never become 288 experimental replicates. **Condition:** pre-established resident plants present versus absent, stratified by site and balanced across 12 fixed N doses. **Outcome:** final measured biomass, *not* proven invasion success.

Define `p = (# tanks with Y>0) / (# observed tanks)` and `m+ = mean(Y | Y>0)`. Then the arithmetic identity `mean(Y) = p × m+` holds exactly. It is **not** a causal mediation decomposition, because `Y>0` itself can be affected by residents, nitrogen, site or taxon identity. In particular, comparing `m+` across experimental arms **conditions on a post-treatment variable** and can introduce selection bias.

| Site and native-resident condition | Tanks with **non-native+hybrid biomass >0** | Final-positive share | All-24-tank mean g/m² | Mean among positive tanks g/m² |
| --- | ---: | ---: | ---: | ---: |
| ESGR, bare/no residents | **24/24** | 100.0% | **277.287** | **277.287** |
| ESGR, residents | **3/24** | 12.5% | **6.417** | **51.339** |
| UMBS, bare/no residents | **24/24** | 100.0% | **828.155** | **828.155** |
| UMBS, residents | **19/24** | 79.2% | **244.715** | **309.113** |

**Exact arithmetic cross-check:** The ESGR resident/bare **final-positive share ratio is 0.1250**, the positive-tank conditional mean ratio is **0.1851**, and their product equals the all-tank mean ratio **0.0231**. At UMBS those factors are **0.7917** and **0.3733**, with product **0.2955**. These are multiplicative **accounting facts**, not estimators of the causal contribution of "prevention" versus "growth inhibition."

**Further outcome-definition check:** at UMBS with residents, the original all-three-colonizer `Inv_DW_m2` remains positive in **21/24** tanks, whereas the non-native+hybrid subtotal is positive in only **19/24**. The two extra final-positive tanks owe that status to the **native introduced `T. latifolia`**; the distinction matters to how an evaluator would describe successful alien colonization.

## 3. Zero-threshold sensitivity

The original final-biomass values include exact zeros and some small positive measurements. Without an authenticated instrument limit-of-detection or quantification and no complete published final Methods, do **not** reclassify small positives as measurement errors. Instead vary *illustrative* cutoffs, while clearly labeling them as **researcher-selected sensitivity thresholds**, not original authors' operational definitions.

| Site/group | `Y>0` | `Y>0.1` | `Y>1` | `Y>10` g/m² |
| --- | ---: | ---: | ---: | ---: |
| ESGR bare | 24/24 | 24/24 | 24/24 | 24/24 |
| **ESGR residents** | **3/24** | **2/24** | **2/24** | **2/24** |
| UMBS bare | 24/24 | 24/24 | 24/24 | 24/24 |
| **UMBS residents** | **19/24** | **19/24** | **19/24** | **16/24** |

There is **no source-backed prevalence p-value or time-to-establishment estimate** in this reanalysis. Nitrogen levels are fixed experimental strata (two replicate tanks/condition/level), and this exploratory split was selected *after* inspecting the source. We do not treat twelve levels as independent random ecological sites or construct confidence intervals by pretending 288 taxon measurements are distinct experimental units.

## 4. Hostile causal review: why the stronger-sounding claim fails

- **P0 — outcome conflation.** `Y=0` at final harvest could mean failure to establish, transient establishment followed by mortality, undetected standing biomass or complete loss before harvest. **Final zero ≠ "never established."** A final-zero classification cannot directly support biological claims about invasion *arrival* or *establishment duration* without longitudinal measurements.
- **P0 — ecological classification.** Three-colonizer biomass includes native `T. latifolia`, so R6 corrected the exotic-only narrative. This round also shows two UMBS resident tanks falsely appear alien-positive if original all-three biomass is treated as a pure invader-presence indicator.
- **P1 — conditioning after treatment.** `m+` is a descriptive mean among observed positive containers; differences in `m+` cannot be interpreted as isolated causal **growth suppression among the same taxa that would have survived in both arms**. That hypothetical principal stratum is unobserved.
- **P1 — statistical identification.** The publicly accessed appendix, original accepted manuscript and journal analysis code were not verified; even if designed as factorial treatments, the downloaded final raw table alone does not recover blocked randomization, all model choices or precise source uncertainty. No repeated measures were supplied here.
- **P1 — construct comparison.** Lennon (2003) used repeated *Daphnia* detection under manipulated nutrients; Dzialowski (2007) used a strict **final density above release level** after fixed inoculation; Petruzzella (2018) measured **substrate-attached root colonization**, separately from *root presence*, conditional biomass and growth. Calvo final biomass is a **fourth, different endpoint**, not an interchangeable replication of any one selected outcome.
- **P1 — isolated biodiversity effect.** Neither Calvo's resident *presence* intervention nor the selected three designs independently estimates a generic `do(native_species_richness)` effect at fixed identity, biomass and ecosystem context. Species selection/identity, resource supply and predation remain live explanations.
- **P2 — literature selection.** A compelling counterexample abstract from Sperfeld is not enough to label the final article's Methods/Figures verified. The selected three remain better source-audited for the screening exercise than any candidate whose final published full text is not accessible.

## 5. Decision and minimal reproducibility

**R7 finding** = meaningful outcome *measurement* sensitivity and ecological *scope* limitation, **not** evidence that initial establishment probability differed by a particular statistically proven amount, and **not** a new paper for the three-case UI. The public application, its 21 original-paper source-page pins, 5 separately verified Petruzzella supplementary figure captions and one-page methodology remain intact.

Use the existing **Python standard-library** source audit, now with R7 output, against the unchanged original Zenodo ZIP:

```sh
python3 scripts/audit_calvo2025_context.py --zenodo-zip /path/to/verified-original-Calvo-2025.zip
python3 scripts/check_evidence.py
python3 scripts/check_source_pins.py --pdf-dir /path/to/three-original-PDFs \
  --supplementary-pdf /path/to/Petruzzella-original-Data_Sheet_1.PDF
```

The R7 script checks original archive/workbook hashes, 96 unique experimental tanks and identities, per-taxon sums, 48 balanced design cells, final-positive counts for the non-native+hybrid response, threshold sensitivity, `mean=p×m+` and both site-level arithmetic factorizations. It **never modifies source XLSX files, estimates unverified significance, or invokes a background service**.

**Status:** research source arithmetic **PASS**; source interpretation **qualified**; full inaccessible alternative paper PDFs **HOLD**; independent qualified scientific review **NOT RUN**; final employer submission email **NOT SENT**, pending the candidate's explicit approval.
