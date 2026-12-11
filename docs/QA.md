# EcoAIRE technical and scientific verification receipts — R3 / R2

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
