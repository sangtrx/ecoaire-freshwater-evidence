# EcoAIRE technical and scientific verification receipts — R8 / R7 / R6 / R5 / R4 / R3 / R2

## R8 — primary publication effect uncertainty + unpublished manuscript counterexample (12 December 2026)

**Scope:** Three selected published freshwater studies, production HTML/JS/CSS, evidence matrix and 521-word methodology **UNCHANGED**. [R8 source and counterexample audit](R8_PRIMARY_EFFECT_AND_SPERFELD_MANUSCRIPT.md). No independent scientific sign-off.

| Gate | Status | Evidence and limits |
| --- | --- | --- |
| Dzialowski (2007) original published PDF | **PASS** | Author-hosted 11-page original SHA-256 `232d7d78d118cca3de7a990d1e80f3d0411b76e4f6aabc1712feea3c4eb34360`. Printed pp.260–261 (PDF pages 4–5) visually checked. Established means final *Daphnia* density above initial 0.05/L; 4/8 low-native LZ vs 0/16 AZ+IP; original 3-food-web×2-phosphorus G²=10.52, p=.005. |
| Collapsed 2×2 Fisher and Newcombe uncertainty | **PASS (derived, distinct estimand)** | `scripts/audit_dzialowski_2007_uncertainty.py --original-pdf ORIGINAL.pdf` verifies exact original PDF SHA and paper claims. 2-sided Fisher p=.00658762; risk difference +0.50, Newcombe-Wilson 95% CI [+0.155637,+0.784784]. **Not** original multifactor G², **not** richness-only causality. |
| Hypothetical endpoint reclassifications | **PASS, purely sensitivity** | 3/8 vs 0/16 p=.02767; 4/8 vs 1/16 p=.02767; 3/8 vs 1/16 p=.09091. Does not claim any recorded tank is mislabeled. |
| Sperfeld et al. 2010 published *Oecologia* paper | **HOLD** | DOI `10.1007/s00442-010-1594-4` title/abstract verified from PubMed, **full final published PDF and figure data unverified**. |
| Sperfeld predecessor manuscript in Schmidtke 2009 dissertation | **INDEXED TEXT ONLY, PDF VISUAL/SHA UNVERIFIED** | Original doctoral thesis Chapter IV labels manuscript `submitted, Oecologia`; indexed Methods (printed pp.86–88), Results (89–91) and Table1 (p.98) inspected. Thesis download returned 429; PDF screenshot was unavailable. Initial 3/4/6 native species (10 treatments each), 13 herbivore extinctions, accidental food-alga introduction; two invaders lack source-reported *richness* trend, although `Cryptomonas` has small positive Shannon H′ association after stepwise adjustment (p=.035), **not a causal richness effect or journal-final claim**. |
| R8 selected source and new negative controls | **PASS (local BigLinux original sources)** | Three original selected PDFs **21/21** article-source page anchors, Petruzzella original supplementary **5/5** captions, 521-word methodology; historical Hi-K workbook SHA/metadata, Dzialowski original PDF SHA/source claims, self-contained two-sided exact and Newcombe test, Petruzzella and Calvo original-source sensitivity, Gu 2014 candidate caveat, Node syntax and git diff PASS. Deliberate Dzialowski PDF byte corruption **SOURCE_SHA_FAIL** and deliberately changed 4/8→3/8 code **SOURCE_COUNT_GUARD_FAIL**; both fail-closed. Primary HTML/JS/CSS, evidence JSON, original methodology and two old screenshots **byte unchanged** from prior R7. |
| R8 public Pages build and actual browser | **PENDING** | After merge require exact SHA readback, real Chrome three cards + H/O/C/E + source link and mobile checks. |
| Independent review / email | **HOLD / NOT SENT** | Internal paper review cannot replace qualified independent scientist; no employer-facing email without owner authorization. |

---

## R7 — source-grounded two-part final-biomass sensitivity (12 December 2026)

**Scientific scope:** This is a secondary external-data check, **not a fourth selected case**. No change to the three original H/O/C/E studies, the live application, or its one-page methodology. Internal audit only; **independent qualified ecological scientific review NOT RUN**. [Detailed R7 critique](R7_TWO_PART_OUTCOME_VALIDITY.md).

| Gate | State | Verified evidence and inference boundary |
| --- | --- | --- |
| Original Calvo 2025 deposited ZIP and Excel provenance | **PASS** | SHA-confirmed 57,283-B Zenodo ZIP `99412e87dabe15de23a5539c3e96755cfc5f42e1f9d66d4b4bb48321580e3643`, both original XLSX file hashes, **96 tanks / 288 nested taxon rows**, balanced 2 sites × 12 N levels × 2 resident conditions × 2 tanks, exact repeated biomass accounting per original tank. Source files unchanged. |
| Target status, nesting and outcome definition | **PASS / qualified interpretation** | Only `TYAN+TYGL` (non-native *T. angustifolia* + invasive hybrid *T. × glauca*). Original `Inv_DW_m2` also includes native `TYLA`; taxon code crosswalk inferred from source abbreviations and publisher abstract, detailed codebook not independently recovered. `Y>0` is **positive final biomass**, not evidence of never/ever establishing. |
| Two-part outcome identity | **PASS (original data arithmetic)** | ESGR residents **3/24** positive vs bare **24/24**; resident all-tank mean **6.417** g/m², conditional-positive mean **51.339**. UMBS residents **19/24** vs bare **24/24**; resident mean **244.715**, positive mean **309.113**. Directly verified `mean(Y)=P(Y>0)×mean(Y|Y>0)` to 1e−8 for four site×group cells; positive-share×positive-size ratios equal overall mean ratios to 1e−12. |
| Native-only final-positive misclassification | **PASS (accounting)** | UMBS residents all three added-colonizer taxa positive **21/24**, while non-native-plus-hybrid positive only **19/24**: the difference is **2 tanks positive solely due to native TYLA**. ESGR resident native-only added-colonizer positive count **0**. |
| Sensitivity to arbitrary positive threshold | **PASS (descriptive only)** | ESGR residents `Y>0`: **3/24**, `Y>0.1/1/10`: **2/24**; UMBS residents `Y>0/0.1/1`: **19/24**, `Y>10`: **16/24**. No verified original limit of detection: alternative cutoffs must **not** be portrayed as journal definitions. |
| Source access recheck | **PARTIAL / HOLD** | Published Sperfeld 2010 and Taylor & Duggan 2012 final Springer full-text remain closed (OpenAlex/Semantic Scholar and direct Springer URL returned HTML rather than original PDF); a 2025 Calvo author manuscript is indexed at Michigan DeepBlue but the actual file returned HTTP **403**, so its full Methods and model were NOT inspected. No invented final-PDF parity. |
| Original three-study H/O/C/E and actual public Pages | **TECHNICAL PASS (research SHA `eb8ba1e5e7b6535a185d8925801063ac618f30ca`)** | Local original-PDF source checks **21/21** and Petruzzella original supplementary captions **5/5**; 521-word one-page methodology. Deliberate `Y>=0` incorrect-positive-label code and corrupted original Zenodo ZIP were both rejected fail-closed. `index.html`, `app.js`, `styles.css`, `data/evidence.json`, methodology and prior screenshot PNGs all byte-unchanged. Actual GitHub Pages build state **`built`**, **14 publicly served files** (source, docs, script, existing screenshots) HTTP 200 and exact SHA-256 match to research SHA. Separate ephemeral Chrome 150 headless session visited **real public URL**: three original studies, H/O/C/E pins **3/6/3/9**, Petruzzella-only 5 Evidence refs first PDF page 5, meaning-vs-measurement interaction, no raw markdown markers, no overflow at 320/390 px, **0 uncaught JavaScript exceptions**. Only ephemeral browser closed; main owner Chrome untouched. R4 screenshots remain re-used (not falsely labeled new R7 images); final QA-receipt commit recorded separately in issue #2455. |
| Inferential causality and independent scientific review | **HOLD** | Post-treatment conditioning on positivity creates selection bias; final zeros do not identify initial establishment failure. Not authors' fitted model, no unsupported p-values, no independent external review. Final screening email NOT SENT. |

---

## R6 — taxon-specific endpoint and pooling falsification (12 December 2026)

**Decision:** Source-verified **contextual** comparison only; unchanged three-paper H/O/C/E study set and 521-word one-page methodology. [R6 scientific critique](R6_TAXON_SPECIFIC_FALSIFICATION.md). No independent ecological reviewer was engaged.

| Gate | State | Source-grounded evidence |
| --- | --- | --- |
| Original deposited raw-data integrity | **PASS (retested with R6 code)** | Exact Calvo 2025 Zenodo original ZIP SHA-256 `99412e87dabe15de23a5539c3e96755cfc5f42e1f9d66d4b4bb48321580e3643`, both XLSX internal source hashes, 96 unique tank IDs, 288 taxon rows, 48 design cells (2 replicates each), 3-taxon and two additional tank biomass accounting identities. Originals unchanged. |
| Species status and taxon-code construct validity | **QUALIFIED/explicit** | Publisher paper DOI `10.1002/eap.70029` identifies non-native `T. angustifolia`, invasive hybrid `T. × glauca`, and native `T. latifolia`. Spreadsheet code mapping `TYAN/TYGL/TYLA` is inferred from abbreviations and the three taxon columns; separate detailed data dictionary not located. **Do not** call `Inv_DW_m2` exclusively exotic. |
| Revised species-specific biomass contrast | **PASS (descriptive arithmetic only)** | R6 extended `python3 scripts/audit_calvo2025_context.py --zenodo-zip ORIGINAL.zip` now prints per-site TYAN, TYGL, TYLA and non-native-plus-hybrid means, ratio-of-means reductions, each fixed-N sign, and 12 leave-one-N-out sensitivity values. ESGR non-native/hybrid 277.287 → 6.417 g/m² (97.69%); UMBS 828.155 → 244.715 g/m² (70.45%). Original pooled all-three response still retained and labeled. |
| UMBS high-N R5 aggregate sign decomposition | **PASS (deterministic cross-foot)** | At N=45, group mean resident-minus-bare `TYAN −157.091`, `TYGL +157.620`, **native TYLA +123.266**, non-native-plus-hybrid **+0.529** and original all-three **+123.795 g/m²**. Source two tanks per group. Audit asserts per-taxon sum equals original reported aggregate to tolerance <1e−6. **No causal reversal inference.** |
| Leave-one-fixed-nitrogen-level out | **PASS (deterministic sensitivity, NOT CI)** | ESGR non-native/hybrid 12/12 N levels resident mean lower, 11-level leave-one-out reduction 97.24–99.70%; UMBS 11/12, 67.31–83.34%. No confidence interval, significance claim, original mixed-model replication or species-richness intervention inferred. |
| Selected source papers, browser and exact public deployment | **PASS for source commit `3d8ba861d89243a686bd0caefb627a626382181b`** | R6 original Calvo ZIP/XLSX source and newly separated taxon-identity means PASS; 21/21 original three-paper PDF source anchors, 5/5 original supplementary figure captions and 521-word submission methodology PASS. No modifications to `index.html`, `app.js`, `styles.css`, `data/evidence.json`, `docs/METHODOLOGY.md`. GitHub Pages latest build `built`, **14 public source/docs/scripts/data/screenshot files HTTP 200 and exact source-commit SHA-256 match**. Dedicated isolated Chrome150 visited the actual public URL: exactly 3 primary cards, H/O/C/E source counts 3/6/3/9, 5 Petruzzella-only Evidence refs starting original PDF p.5, 320px/390px no horizontal overflow, zero uncaught JS exceptions; own tab and browser terminated without affecting owner Chrome. Previous R4 images remain unchanged and are **not claimed new R6 screenshots**. Final QA-receipt commit and exact byte readback recorded in canonical issue #2455. |
| Independent ecological reviewer / screening email | **HOLD / NOT SENT** | Current evidence does not constitute qualified independent scientific sign-off or applicant approval for outgoing email. |

---

## R5 research extension — long-run external data and source-version controls (12 December 2026)

**This is additional scientific context, not a fourth selected case or a changed H/O/C/E.** The three fully inspected published articles and the <600-word submission methodology are unchanged. [R5 critical review](R5_EXTERNAL_VALIDITY_AND_SOURCE_VERSIONS.md).

| Gate | Scientific / technical status | Evidence, limitations |
| --- | --- | --- |
| Taylor thesis: original full source | VERIFIED (thesis) | 94-page original 2010 MSc dissertation from University of Waikato, SHA-256 `85a80cb7a2e9aaf5f366786077b1ac88850211407f9ba5327652e64ad16ef5bb`. Original printed p.39 (physical p.48), Table4 p.42 (physical p.51), Figure17 p.54 (physical p.63), plus Methods/Results; two pages visually inspected. |
| Taylor & Duggan 2012 journal: final-paper parity | **HOLD** | Published abstract gives mean seeded richness **3.8** vs controls **2.6** at month12; thesis gives **4.6** vs **2.6**. Different source versions; exact final published 2012 PDF unavailable, so no assertion of reason or article-page replication. Eight controls and nine treatments received introductions in thesis, rather than all 20 tanks. |
| Calvo 2025 original Zenodo ZIP | VERIFIED | [DOI](https://doi.org/10.5281/zenodo.14983664); size **57,283 bytes**, SHA-256 `99412e87dabe15de23a5539c3e96755cfc5f42e1f9d66d4b4bb48321580e3643`, MD5 `f7e218f2f8d01aef66c11bf53b4c1d18`; CC BY 4.0. Contains exactly two Excel data tables. Originals remain unmodified and are **not redistributed**. |
| Full raw external data audit | VERIFIED (descriptive data only) | `python3 scripts/audit_calvo2025_context.py --zenodo-zip ORIGINAL.zip`: original ZIP and two workbook SHA checks, **96 tanks/288 taxon rows**, 3 taxa per tank, sums match total added-colonizer biomass and total biomass identities, balanced **2 sites × 12 nitrogen levels × 2 resident conditions × 2 replicate tanks**. **288 species rows are not 288 independent tanks**. |
| Site-specific measured biomass | VERIFIED descriptive, **not original model** | Deposited final added-colonizer biomass (includes *native* `T. latifolia`): mean **ESGR** 499.567 g/m² without residents vs 26.629 with residents (**94.67%** reduction); **UMBS** 1100.707 vs 324.920 (**70.48%** reduction). Over 12 N levels, per-level resident-minus-control mean negative 12/12 ESGR and 11/12 UMBS. Only high-N UMBS N=45 has positive difference, with two tanks per condition; do **not** infer reversal, causal threshold or p-value. |
| Calvo 2025 publisher inference / full paper | **NOT REPRODUCED / FULL JOURNAL PDF UNVERIFIED** | PubMed/publisher abstract reports 5 growing seasons, 2 sites and contextual site×N differences; original Zenodo final biomass is available. No article-specific fitted statistical model, per-season trajectory or numerical confidence band was recreated. |
| Public app and source deployment | **PASS (actual public Pages, research SHA 2d1b95f)** | GitHub Pages latest build `built`; **13 tested publicly served files** (original 3-case HTML/JS/CSS, original evidence JSON, documentation, R5 report/script, methodology, existing screenshots) HTTP 200 and exact SHA-256 equal `2d1b95f`. Dedicated ephemeral Chrome 150 profile visited actual live URL: 3 original study cards remain, H/O/C/E source-pin counts **3/6/3/9**, Petruzzella-only Evidence 5 source references starting original PDF p.5, no raw Markdown markers, responsive 320/390 px zero horizontal overflow, **zero uncaught JS exceptions**. The isolated browser and tab were closed without touching the owner Chrome. No app/source case changed; R4 screenshots reused, not falsely claimed re-captured for R5. Final QA-receipt commit tracked in canonical issue #2455. |
| External independent scientist and TIB application submission | **NOT RUN / NOT SENT** | Internal hostile source checks do not constitute an independent ecological review. Employer submission requires applicant authorization. |

---

## R3 multi-pass research — pre-deployment verification (11 December 2026)

**Science status:** Extended internal paper-level and numerical source audit completed. An independent scientific reviewer has **NOT RUN**. No final email submitted. See [R3 multi-pass report](R3_MULTIPASS_RESEARCH.md). Source-research R3 commit: `364ed151097d6ffff680271e19dd33286a395b3c`. Browser test and images below were obtained from the actual public Pages deployment, not merely localhost. The final screenshot/QA receipt commit is separately identified by the canonical GitHub issue.

| Gate | State | Evidence |
| --- | --- | --- |
| Original TIB invitation and source contract | PASS | Original employer PDF re-opened via Gmail; the task requires Hi-Knowledge hypothesis, exploration of annotated XLSX, and three contrasting freshwater papers, not necessarily three papers all coded in that historical XLSX. |
| Historical workbook integrity | PASS | Source SHA-256 verified; OOXML modified 2017-10-17T10:22:25Z; newest listed Relevant papers year 2015, 170 bibliographic rows. `python3 scripts/check_workbook_snapshot.py --xlsx ORIGINAL.xlsx` PASS; no historical code invented for 2018 study. |
| All original paper PDF page references | PASS (locators) | 21/21 anchors matched exact page text in three original downloaded PDF files after SHA verification; new Petruzzella colonization result pinned to printed p.5, PDF page5. Does not validate causal inference. |
| Petruzzella source-number sensitivity | PASS (derived arithmetic) | 4/6 bare versus 5/66 planted tanks with attached invader roots; two-sided Fisher p=0.001626 (source rounds p=0.002). Derived +59.1 percentage-point risk difference. Original GLMM NOT independently reproduced. |
| Within native-planted tank comparison | PASS (derived arithmetic, scientific limits) | 3/24 one native, 2/36 two native, 0/6 four native; posthoc unblocked 1 vs 2–4 Fisher p=0.344876; conditional richness-score test p=0.190240. No block- or identity-adjusted original individual tank data. |
| Three negative regression checks | PASS | Mutate one successful rooting count: fail; change Petruzzella source page 5 to 6: PIN_FAIL; corrupt XLSX source: SHA failure. 3/3 deliberate corruptions blocked. |
| R3 deterministic data / static checks | PASS | Evidence 3×4 facets and 21 source pins; source workbook metadata and no 2018 expert label; 493-word one-page methodology; Node syntax, git diff. |
| R3 actual local browser interaction | PASS | Chrome 150 temporary CDP test tab on locally served real app: three studies, H/O/C/E link totals 3/6/3/9, Petruzzella E subset 5 links first to PDF page5, p=0.345 citation visible, 390px and 320px no overflow, zero uncaught JS exceptions; tab closed. |
| R3 public GitHub Pages deployment | PASS (observed on R3 research commit) | GitHub Pages API latest build `built` after research SHA `364ed151097d6ffff680271e19dd33286a395b3c`; live `data/evidence.json` returned 3 studies with **21** PDF citation pins; checked public static source assets against local bytes. |
| R3 actual public browser | PASS | Dedicated Chrome 150 temporary CDP tab at **https://sangtruong.me/ecoaire-freshwater-evidence/**: renders 3 studies with 2018 "Not coded" historical label, H/O/C/E 3/6/3/9 pins, meaning interpretation working, Petruzzella-only Evidence 5 original-PDF references starting PDF p.5, contains both source p=0.002 and labeled post-hoc p=0.345, expanded eight caveats, no horizontal overflow at 320px or 390px, zero uncaught JS exceptions; tab closed. |
| R3 desktop/mobile production screenshots | PASS (content and visual inspection) | `screenshots/desktop-comparison.png` (1440x1260; real deployed Evidence view) and `screenshots/mobile-comparison.png` (390x1000; real deployed Petruzzella Evidence/cautions) captured via Chrome Page.captureScreenshot; visually inspected before release. Final upload byte readback verified separately. |
| Original experimental data GLMM re-fit | NOT RUN | Source-level raw tank values, random blocks and covariates unavailable; exact summary-count tests are not the authors' model. |
| Independent scientific reviewer and applicant submission | NOT RUN | Source access and self-critique are not independent scientific approval; final email requires express applicant authorization. |

---

## R4 — primary-figure, endpoint and supplementary scientific QA (12 Dec 2026)

**Research authority:** Original 2018 published Petruzzella PDF + separately downloaded original six-page supplementary `Data_Sheet_1.PDF` + complete 2013 Michelan final published PDF + original historical Hi-Knowledge XLSX. [Detailed R4 scientific audit](R4_FIGURES_AND_RIVALS.md). This is **internal hostile source review**, **NOT** a qualified independent ecological reviewer sign-off; raw mesocosm data remain unavailable.

| Evidence gate | Status | Reproducible receipt |
| --- | --- | --- |
| Original Petruzzella published figure **numbers** | **VISUAL PASS, not machine-text PASS** | Opened original SHA-confirmed article PDF **page 6** as an image. Figure 1A chart contains χ²=9.25, p=0.002; Fig.1B χ²=11.19, p<0.001; Fig.2A F=14.81, p<0.001; Fig.2B χ²=8.87, p=0.002; Fig.2C F=11.75, p=0.001. These labels are drawn into chart graphic and are **NOT** extractable using pdftotext/HTML searching. Source-pin text checks only validate **page location**, never those numeric graphics. Initial missing-text alarm was a **false positive**, then independently resolved by actual visual inspection. |
| **Two root endpoints separated** | **SCIENTIFIC CONTENT FIX** | Source Methods p.4 defines successful **sediment-attached** colonization; separately models **root presence/formation** (Fig.1A, p.6). Supplementary Fig.2 p.3 displays aerial roots on floating propagules prior to substrate attachment. Original Fisher and GLMM happen to each report p=0.002 but do **not** necessarily test the same event. R3 post-hoc p=0.345 pertains **sediment-attached count comparison only**, not to Fig.1A. |
| Original Petruzzella supplement file | **PASS** | NCBI PMC OA public S3 original object `PMC5811644.1/Data_Sheet_1.PDF`; **410,401 bytes**, six pages, SHA-256 `533552bf5bf8bdf192d5ea9b7253ab2981de367c3ab5c9a11ae0d5c570cee6dc`. Original pages 2–6 show Supplementary Figs 1–5. Optional `scripts/check_source_pins.py --supplementary-pdf` validates checksum and all five figure-caption positions. No source PDF is redistributed. |
| Supplementary mechanism evidence | **QUALIFIED, NO MEDIATION CLAIM** | Supplementary Fig.3 illustrates rooted-canopy obstruction, Figs.4–5 display treatment mean nutrient series (n=6). Not separately randomized physical exclusion or nutrient-depletion mechanisms. No raw per-tank data for GLMM available. |
| Independent rival Michelan et al. 2013 | **FULL TEXT SOURCE PASS; NOT SELECTED** | Original PLOS DOI `10.1371/journal.pone.0060004` published 8-page full PDF SHA-256 `49a5eeff0d80efe09c825734d63851198009897169d644ccdb1178224dd4b690`, Methods printed p.2, Results p.3 and Table1 p.4 visually read. 60-tray richness arm (0/1/3/5 native species) and separate 85-tray density arm; Table1 `p=0.015` invader sprout length, `p=0.026` root dry mass, `p=0.657` invader aboveground mass. Original Hi-K workbook row117 **Supported** but habitat historically `Terrestrial`, despite published freshwater-shallow-water framing. Metadata disagreement preserved without relabeling. |
| R4 structural source/script | **PASS (BigLinux)** | `python3 scripts/check_evidence.py` 3×4 populated facets, 21 pins, two root outcomes must stay separate, 521-word method; `scripts/check_source_pins.py --pdf-dir ORIGINAL --supplementary-pdf Data_Sheet_1.PDF` 21/21 main original-paper pins + 5/5 supplementary captions (original SHA-256 verified). `scripts/audit_petruzzella_colonization.py`, original workbook audit, Node syntax and git diff PASS. Deliberate mutation of endpoint distinction, supplement bytes and observed counts: 3/3 fail-closed. |
| R4 isolated local real-browser app | **PASS** | Separate ephemeral Chrome 150 headless profile on BigLinux, dynamic DevTools port (not the owner's CDP 9222), local static HTTP server: 3 studies, H/O/C/E 3/6/3/9 pins, all claims distinguished for Petruzzella O/E, 5 Evidence pins and 10 caveats, responsive 320/390px no overflow and **0** uncaught JS exceptions. Isolated tab, Chrome process and local server terminated. |
| R4 public deployment, Chrome and screenshots | **PASS (source commit 4d4d8d7, public site)** | GitHub Pages build state built; public JSON, code, methods and R4 research files served HTTP 200 with SHA matching the source commit. Dedicated ephemeral Chrome 150 headless browser visited actual Pages URL: 3 cards, H/O/C/E source pins 3/6/3/9, distinct sediment-ATTACHED colonization and root PRESENCE/FORMATION, 5 Petruzzella Evidence references (first PDF page 5), 10 caveats, no overflow at 320/390 px, zero uncaught JS exceptions. Plain-text study fields no longer show raw Markdown bold markers. Visually inspected actual live-site desktop (1440x1260) and mobile (390x1000) screenshots. Temporary browser closed; owner Chrome untouched. Final screenshot/QA commit and exact public byte readback recorded separately in issue #2455. |
| External scientific review / candidate submission | **NOT RUN / NOT SENT** | Do not claim independent review or submit final email without explicit applicant approval. |

---

**Target repository:** https://github.com/sangtrx/ecoaire-freshwater-evidence

**R2 research-and-code commit:** `de4bb452e12e824adadbe0af966365255d3fb796`; real-browser live deployment observed on 11 December 2026 (BigLinux `epic`).
**Public GitHub Pages:** https://sangtruong.me/ecoaire-freshwater-evidence/
**Owning issue:** https://github.com/sangtrx/sang-workspace/issues/2455
**Screening deadline:** 31 December 2026, 23:59 CET.
**Final screening email:** NOT SENT; requires explicit applicant authorization.

## Scientific/source gates (independent of app tests)

| Gate | State | Measured evidence |
| --- | --- | --- |
| Original Hi-Knowledge BR hypothesis and expert workbook | PASS | Original network JSON and 72,777-byte expert BR workbook downloaded; original SHA-256 recorded; workbook selects Lennon row 94 (Questioned), Dzialowski row 56 (Supported); Petruzzella 2018 *has no historical expert label*. |
| Full original scientific papers | PASS (source material) | Original author-hosted Lennon 2003 and Dzialowski 2007 PDFs, original publisher-hosted Petruzzella 2018 PDF, bytes downloaded and original SHA-256 matched. Distinct taxa and freshwater experimental designs. |
| DOI/title/author metadata | PASS | Three original paper DOIs and title/author/journal records cross-checked with Crossref metadata. |
| Source location pins | PASS | `python3 scripts/check_source_pins.py --pdf-dir <original-pdf-folder>`: 20/20 original-source excerpt anchors matched **the documented PDF page** and file SHA-256. Negative test changed Dzialowski 2007 establishment source to wrong page 6 and correctly emitted `PIN_FAIL` (exit 3). Checks citation placement, **not** scientific inference. |
| Original empirical statistical claims | PARTIAL | Paper-reported `p`, `F`, `χ²` summarized against visible original article figures and text; raw experiment-level measurements unavailable for independent model replication. |
| Gu 2014 historical candidate | SCREENED OUT | Published five-site mean-catch summaries gave slope +0.101713 and `R²=0.800214` under **ratio-of-means** regression vs original reported negative `R²=0.988` using unavailable aggregation. This difference is **not proof of a publication error**. Detailed reproducibility and limitations in `docs/CANDIDATE_AUDIT.md`. |
| Internal hostile scientific review | COMPLETED, NOT INDEPENDENT | `docs/RESEARCH.md`: nutrients versus richness; resident richness/biomass confounding; identity/functional-group mechanism; detection vs population establishment vs fragment rooting; no unsupported general causal estimate. |
| Independent scientific referee/second-author review | NOT RUN | No external expert scientific approval is claimed. |

## Software and user-journey gates

| Gate | State | Evidence |
| --- | --- | --- |
| Data schema and controlled caveats | PASS | `python3 scripts/check_evidence.py`: three selected original studies, four nonempty H/O/C/E facets each, 20 page-verified pins, no historical label fabricated for 2018, one-page methodology (405 words), truthful AI disclosure. |
| JavaScript syntax | PASS | `node --check app.js` on BigLinux. |
| Local real-browser interactions | PASS | Chrome 150 from temporary dedicated CDP tab on BigLinux, HTTP-served working tree: three cards `2003/2007/2018`, accurate “Not coded” for 2018, H/O/C/E transitions with 3/6/3/8 source pins, measurement/meaning switching, Petruzzella E-only 4 linked original PDF sources. Mobile 390 and 320 px with 0 horizontal overflow; 0 uncaught JS exceptions; tab closed. |
| Public R2 GitHub Pages build / static delivery | PASS | GitHub Pages API build `built` on research source SHA `de4bb452e12e824adadbe0af966365255d3fb796`. Live JSON returned `lennon2003,dzialowski2007,petruzzella2018`; all public `index.html`, `app.js`, `styles.css`, `data/evidence.json`, README, method/review/audit documents loaded over HTTPS. Final receipt commit checked separately. |
| Public R2 real-browser interaction | PASS | Dedicated temporary Chrome 150 CDP tab at **actual public Pages URL** rendered 3 cards with 2018 expert-label absence, switched H/O/C/E (**3/6/3/8 citation pins**), selected `meaning` and `measurement`, filtered Petruzzella `E` to **4 figure-specific original-PDF links**, expanded **5 limitations**, checked **390px and 320px** widths with no overflow, 0 uncaught JS exceptions; test tab closed. |
| Public R2 desktop/mobile screenshots | PASS | Both screenshots under `screenshots/` were captured with Chrome `Page.captureScreenshot` **on deployed Pages**, visually examined, replacing old Gu/R1 views. Desktop: 1440×1260 three paper cards; mobile: 390×1000 Petruzzella Evidence with caution list. |
| All original external sources reachable from verifier | PASS (current checks) | Original author-hosted Lennon and Dzialowski PDFs, Frontiers original Petruzzella PDF, and Hi-Knowledge workbook each returned HTTP 200 with appropriate PDF/ZIP signatures. Does not promise reachability for users on every network. |
| Final applicant submission email | NOT SENT | Owner authorization is mandatory; email body must contain **only** the public GitHub repository link. |

### Reproducibility

```sh
python3 scripts/check_evidence.py
python3 scripts/audit_gu2014_site_summaries.py
python3 scripts/check_source_pins.py --pdf-dir /path/to/three-original-pdfs
node --check app.js
python3 -m http.server 8000
```

The original protected employer invitation is not copied to the repository, and published journal PDFs are **linked rather than republished**. An anchored excerpt in a PDF does not independently verify ecological causal inference. No backend, paid cloud service, GitHub Actions or hosted CI was used for these checks.
