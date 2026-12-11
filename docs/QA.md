# Actual deployment / verification receipt

Project: TIB EcoAIRE 44/2026. Observed: 11 Dec 2026, BigLinux epic.
Public app: https://sangtruong.me/ecoaire-freshwater-evidence/
Public code: https://github.com/sangtrx/ecoaire-freshwater-evidence

| Gate | Status | Observed evidence |
| --- | --- | --- |
| Original Hi Knowledge & selected expert workbook | PASS | Downloaded original hypothesis network JSON and expert-annotated BR Excel. Selection rows 94, 56, 71. Workbook SHA-256 retained in data. |
| Primary scientific source identification | PASS with qualification | Lennon (2003), Dzialowski (2007) author-hosted original PDFs downloaded and printed page/figures inspected. Gu (2014) original publisher full-text inspected via indexed full PDF, but raw host download blocked HTTP 403; no local hash for Gu. |
| H/O/C/E coverage | PASS (structural, not scientific external audit) | `python3 scripts/check_evidence.py` validates three paper records, 4 populated facets, source pins, selected workbook rows, disclosure and method length (377 words). |
| Scientific adversarial review | INTERNAL ONLY | docs/RESEARCH.md identifies and limits all key causal and ecological inferences; independent scientist/provider review NOT RUN. |
| JavaScript static check | PASS | `node --check app.js` |
| GitHub Pages build and static delivery | PASS | GitHub Pages API status `built`; live HTTPS HTML, CSS, JS and evidence JSON all HTTP 200. |
| Deployed interactive Chrome 150 | PASS | New temp CDP tab at actual public site: renders 3 studies, switches O (6 pins) and E (6 pins), meaning tab, Gu-only filter (2 pins), expands cautions (4), no uncaught JS exceptions. Temporary tab closed. |
| Responsive UI | PASS (390px) | Chrome device emulation: inner width 390px, document scroll width 390px. Actual desktop/mobile screenshots captured from deployed page. |
| Every external paper URL accessible | PARTIAL | Author-hosted Lennon and Dzialowski original PDFs and Hi-K Excel HTTP 200. Publisher Gu (2014) PDF/DOI returns HTTP 403 from verification host; likely publisher/network access controls. |
| Human or independent scientific referee approval | NOT RUN | No external independent scientific reviewer; no claim of one. |
| Applicant final submission email | NOT SENT | Explicit owner approval required, email body only repository URL. |

The result is a three-study *interpretive comparison*, not independent causal identification. The 2003 experiment randomized nutrient supply, not richness; the 2007 experiment changed native richness and biomass together; the 2014 paper investigates an already-established fish, not prevention of colonization, with nested tank structure and field-catch confounding.

Raw copyrighted journal PDFs and private employer invitation are not published. Source annotations are paraphrased and original sources linked. No backend, actions, or paid services used.
