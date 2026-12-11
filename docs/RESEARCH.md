# Phase 1 — hypothesis feasibility, evidence adjudication and hostile scientific review

**Authoritative task:** TIB screening invitation (11 December 2026), deadline 31 December 2026 23:59 CET. **Selection status:** biotic resistance selected for bounded evidence comparison; not a claim of demonstrated general ecological law. **Evidence date:** 11 December 2026.

## Shortlist and rationale

1. **Biotic resistance — selected.** Exact Hi-K definition and Excel workbook provided in `data/evidence.json`. Original workbook row 94 Lennon (2003) *Questioned*, row 56 Dzialowski (2007) *Supported*, row 71 Gu (2014) *Supported*. All explicitly marked freshwater and experimental in the workbook; we independently checked full papers. Distinct: trophic-state perturbation / native food-web depletion / established invader growth.
2. **Propagule pressure — reserve.** Hi-K defines composite introduction quantity × frequency as driver of success. Highly falsifiable but three accessible freshwater primary papers with clear comparable exposure metrics have not been fully pinned in this phase.
3. **Enemy release — reserve.** Hi-K asserts absence of enemies in introduced range *causes* success. Its Excel contains freshwater parasite comparisons (e.g., Great Lakes gobies), but lower parasite load alone is not proof of the hypothesized causal step. Rejected for this three-paper task given present source coverage.

## Source-backed H/O/C/E — qualified interpretations

| Study | H: tested or interpreted claim | O: intervention/exposure → outcome | C: essential context | E: claim-limited adjudication |
|---|---|---|---|---|
| **Lennon, Smith & Dzialowski (2003)**, Oikos 103:191–203, [DOI](https://doi.org/10.1034/j.1600-0706.2003.12260.x) | Nutrient enrichment predicted to facilitate Daphnia establishment; the richness-resistance idea is *secondary*. | 24 × 300-L tanks; three nutrient treatments; native Shannon diversity and biomass measured; inoculated invader presence monitored. | Indoor freshwater zooplankton, Kansas; *Chydorus* dominance tracked with nutrients. Diversity and identity are non-randomized mediators. | **Challenges simple richness-only resistance:** invader more often present with *higher* diversity, low nutrients/biomass. Does not show richness caused success. See original **pp. 192–193 Methods, pp. 196–197 Results and Fig. 5, pp. 198–199 Discussion/Fig. 6**. |
| **Dzialowski, Lennon & Smith (2007)**, Biological Invasions 9:257–267, [DOI](https://doi.org/10.1007/s10530-006-9030-8) | Native plankton community can prevent invader establishment; predator/nutrients may moderate. | 3 food-web × 2 nutrient treatments × 4 replicates; 15 invasive Daphnia per 300-L tank; final density > initial 0.05 L⁻¹ defines establishment. | Four-week indoor freshwater tanks, Kansas; native richness and biomass co-manipulated. | **Qualified support for resident-community resistance:** 4/8 low-native-zooplankton tanks established vs 0/16 native-enriched tanks; food-web P=0.005, nutrient P=1.0. Not specific to native richness alone. **pp. 259–261 Methods/Table 1, p. 262 Results, pp. 263–264 Figs. 2–4, pp. 264–266 Discussion/Conclusion.** |
| **Gu et al. (2014)**, KMAE 414:07, [DOI](https://doi.org/10.1051/kmae/2014018) | Native fish diversity constrains *growth and relative biomass of already established* Nile tilapia, broadening “resistance”. | 5 river sites, 16 fishery surveys; tilapia catch weight / all catch weight; seven combinations of **1–5 total fish species including tilapia**, with two-week relative tilapia growth. | Pearl/Jianjiang rivers Guangdong plus outdoor tank experiment; catch proxy and compositional/parent-tank structure matter. | **Qualified support for post-establishment suppression:** five-site catch ratio R²=0.988 (n=5), 16-survey ratio R²=0.798; experimental growth R²=0.673. **Not an establishment test**; field correlation is not causal proof. **Article 07p3 Introduction, 07p3–07p5 Methods, 07p6–07p8 Figs. 3–6, 07p8–07p9 Discussion.** |

## Hostile internal scientific review (completed before frontend implementation)

| Challenge | Severity | Resolution for permitted *bounded visualization* |
|---|---|---|
| **Treating expert workbook's Supported/Questioned as proof** | P0 | Keep expert code separate from our current *claim-bounded* interpretation; show exact row and source workbook. |
| **Assigning causal effects to native richness in Lennon (2003)** | P0 | Prohibit. Nutrients were manipulated; diversity, biomass and species composition are observed mediators. Its primary tested prediction concerns trophic state. Shannon diversity is not the same as species count. |
| **Asserting richness, rather than biomass or species identity, caused Dzialowski (2007) results** | P0 | Prohibit. Authors state richness and biomass changed jointly; label *community-level* effect and cite Discussion p. 264. |
| **Mistaking Gu (2014) for direct prevention of fish establishment** | P0 | Prohibit. Authors explicitly study *already established* tilapia (Intro 07p3); evidence only about catch dominance and growth. |
| **Mislabeling Gu experimental richness as 1–5 native species** | P0 | Prohibit. Levels include Nile tilapia; 1–5 total species = 0–4 native fish species in this design (Methods 07p4–07p5). |
| **Confounding of Gu field regressions; overclaim from R²** | P1 | Include n=5 caveat, catch selectivity/effort proxy, spatial-temporal non-independence and missing covariate controls. No global causal statements. |
| **Pseudoreplication in Gu nested tank experiment** | P1 | Label nesting explicitly (7 × 450 L parent tanks, each 3 × 150 L compartments), do not assert 21 independent tanks. Richness level composition also varies. |
| **Dependence between 2003 and 2007 experiments** | P1 | Same research group and Daphnia species; do not count them as fully independent confirmation. Compare experimental design evolution instead. |
| **PDF sources and licensing** | P1 | Link original papers and cite small paraphrased snippets/figure references; do not republish publisher/author PDFs or entire Hi-K expert workbook. |
| **Review provenance** | P0 | This is an *internal* hostile review by the same assistant; **no independent reviewer has run**. Site/README must state this. |

**Adjudication:** **CONDITIONALLY APPROVED FOR IMPLEMENTATION of a qualified three-study comparison**, *not* approval of unqualified general causal conclusions and *not* independent scientific QA. Explicit P0 mitigations are mandatory text-level tests for the frontend. No external submission permission.

## Milestones and evidence gates

- **M0 Intake — PASS:** original employer PDF/mail, issue, source-of-truth Hi-K network retrieved and examined.
- **M1 Hypothesis and publications — PASS (feasibility, claim bounded):** BR selected, primary full texts verified, workbook rows and DOI mapped.
- **M2 Source-linked H/O/C/E — PASS (internal source audit):** all 3 papers x four facets, with exact location pins and limitations in `data/evidence.json`; *independent review NOT RUN*.
- **M3 Code checks and browser behavior — PASS:** Python evidence and Node JavaScript checks PASS; interactive behavior verified in deployed Chrome 150. These technical tests are not independent scientific validation.
- **M4 GitHub Pages real deployment and browser QA — PASS:** Pages build status built; live HTTPS page, JS/CSS and JSON all HTTP 200. Main Chrome 150 temporary tab rendered 3 cards, clicked O/E, switched interpretation, filtered Gu to 2 source pins, expanded caveats; mobile width 390 without horizontal overflow, 0 uncaught JS exceptions. See screenshots and docs/QA.md. **Original Gu publisher PDF/DOI = external 403 from host, link accessibility PARTIAL.**
- **M5 Independent scientific check / final owner QA — NOT RUN.**
- **M6 Submission email — NOT SENT; requires owner's explicit approval.**
