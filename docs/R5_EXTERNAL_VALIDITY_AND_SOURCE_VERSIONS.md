# R5 — External-validity and source-version audit (12 December 2026)

**R6 outcome-definition addendum:** [Taxon-specific decomposition](R6_TAXON_SPECIFIC_FALSIFICATION.md) demonstrates that the UMBS highest-nitrogen all-three-colonizer mean difference (+123.795 g/m²) is almost entirely the added native `TYLA` (+123.266), while non-native `TYAN` (−157.091) nearly cancels the invasive hybrid `TYGL` (+157.620). The pooled R5 `Inv_DW_m2` results remain correct **as sums of three colonizers**, but must not be interpreted as exotic-only invader biomass or a universal reversal of invasion resistance.

**Decision:** Retain the three primary, complete published freshwater papers and their 3×4 H/O/C/E comparison: **Lennon et al. (2003); Dzialowski et al. (2007); Petruzzella et al. (2018)**. The newly retrieved original Taylor thesis and the independently archived **Calvo et al. (2025) wetland mesocosm data** are useful adversarial/context sources, **not an automatic fourth main paper**. This is an internal scientific review; it is **not** an independent, qualified ecological peer-review sign-off.

**Scientific question:** Can the evidence distinguish a broad proposition, “species-rich native communities resist non-native establishment,” from (a) the effect of **having resident vegetation**, (b) **resident biomass, functional identity and community structure**, (c) **nutrient supply**, and (d) changes in the meaning of *establishment* across habitats and observation windows?

## 1. Source-quality ledger

| Source | Access and provenance | What was actually read | Version/interpretation limit |
| --- | --- | --- | --- |
| **Taylor, C. M. (2010), *Reducing establishment rates of non-indigenous zooplankton in constructed waters*, MSc thesis, University of Waikato** | [Official repository original 94-page PDF](https://researchcommons.waikato.ac.nz/server/api/core/bitstreams/81dc7156-cf47-49bb-9f47-cd8ca806bef0/content), source SHA-256 `85a80cb7a2e9aaf5f366786077b1ac88850211407f9ba5327652e64ad16ef5bb` | Original Methods, Results, printed **p. 39** (physical PDF p. 48), **Table 4 printed p. 42** (physical p. 51), **Figure 17 printed p. 54** (physical p. 63); source images visually checked | Thesis is the **2010 predecessor/companion source**, **NOT the publisher's final 2012 journal article**; do not present thesis numbers as journal tables. |
| **Taylor & Duggan (2012), *Biological Invasions* 14:307–322** | [University journal-record/abstract](https://researchcommons.waikato.ac.nz/entities/publication/edee45a9-376f-4172-9ace-59fef236e6ee), DOI [10.1007/s10530-011-0063-2](https://doi.org/10.1007/s10530-011-0063-2); historical Hi-K workbook row **158, Supported** | Published abstract and journal bibliographic metadata, **not the full final journal PDF** | **Full publication-method and table parity HOLD**; cannot use the thesis to certify journal details. |
| **Calvo et al. (2025), *Ecological Applications* 35:e70029** | Journal DOI [10.1002/eap.70029](https://doi.org/10.1002/eap.70029); [publisher/abstract and data availability](https://esajournals.onlinelibrary.wiley.com/doi/10.1002/eap.70029) | Published original abstract and Data Availability statement; **full final journal PDF not retrieved** in this pass | Abstract supports 5 seasons, 2 sites, 12 nitrogen levels and presence/absence of resident vegetation; **no reproduction of authors' fitted model** claimed. |
| **Calvo Rocca (2025), original source dataset** | [Zenodo DOI 10.5281/zenodo.14983664](https://doi.org/10.5281/zenodo.14983664), original 57,283-byte ZIP, SHA-256 `99412e87dabe15de23a5539c3e96755cfc5f42e1f9d66d4b4bb48321580e3643` and public Zenodo MD5 `f7e218f2f8d01aef66c11bf53b4c1d18`; record license **CC BY 4.0** | **Both complete original XLSX tables** read without modifications; validated all 96 tank rows and 288 taxon rows and multiple independent biomass accounting identities | Source is an accessible final-biomass table **not longitudinal per-year trajectories or the original statistical analysis script**. Correct inference level: descriptive, site-specific contrasts only. |
| **Sperfeld et al. (2010), Oecologia 163:997–1010** | DOI [10.1007/s00442-010-1594-4](https://doi.org/10.1007/s00442-010-1594-4), [PubMed bibliographic abstract](https://pubmed.ncbi.nlm.nih.gov/20213148/), historical Hi-K row **144, Undecided** | Original bibliographic/abstract information only, including experiment on phytoplankton richness and herbivory | Final published full text remains inaccessible. Do **not** substitute metadata/abstract for paper-level Figure/Methods QA. Candidate remains **FULL-TEXT HOLD**, despite its high conceptual relevance. |

## 2. Version-difference stress test — Taylor MSc thesis versus journal abstract

### Verified source specifics

Original MSc thesis:
- **20 outdoor 1,400-L tanks**, **10 sediment-egg seeded vs 10 autoclaved-sediment controls**, monitored for **12 months** of community development; seven potential zooplankton species intentionally introduced, followed for an additional **3 months**.
- Thesis printed p. **39** (physical PDF p. **48**) explicitly reports **mean standing richness 4.6** for seeded vs **2.6** controls immediately before introductions at month 12.
- Thesis Table 4 printed p. **42** (physical PDF p. **51**) reports standing-richness group contrast **p=0.0017** and accumulated richness **p=0.0001** at 12 months; by month 15 they were not significantly different (**p=0.124** and **p=0.146**, respectively).
- **Important denominator correction:** though there were ten tanks per arm, **one seeded treatment tank and two control tanks were deliberately excluded from the species-release step**; thus **9 seeded** and **8 control tanks** received introductions. Thesis Figure 17 p. **54** and accompanying Results p. **53** show species-specific success. For example, *Skistodiaptomus pallidus* appears in **88% = 7/8** of introduced controls vs **22% = 2/9** introduced treatments (rounded percentages). This is a species-by-tank outcome; the seven introduced species are **not seven independent ecosystem replicates**.
- The author notes that the seven measured abiotic variables at introduction were **not significantly different between groups**. Such non-significance does **not** prove abiotic equivalence, adequate statistical power, absence of unmeasured differences, or isolation of the causal effect of **species richness alone**. Sediment treatment also alters initial community identity and potentially other properties.

**Published journal abstract, 2012:** quotes **3.8** native standing richness in seeded tanks at month 12 vs **2.6** controls, and **8.2** vs **5.0** accumulated richness. The available 2010 thesis's explicit **4.6** value is **not identical** to the journal abstract's **3.8**. This may reflect changed sampling windows, data inclusion/definition or post-thesis reanalysis; **cause unresolved without final published journal PDF**. Do not pool the two sources, claim an author mistake, or promote Taylor to the three primary papers until final Methods and published tables are available.

**Decision:** The thesis is a primary original research artifact in its own right and a useful source for **hypothesis falsification**, but the hiring task calls for comparison of **published scientific papers**. Keep the final Taylor & Duggan article under source-access HOLD, with bibliographic/abstract content separate from thesis-derived data.

## 3. Five-growing-season external data check — Calvo et al. (2025)

### Data lineage and experimental unit

The deposited ZIP contains two XLSX files:
1. `Dataset_Totalbiomassbytank_Calvo_2025.xlsx`, 96 tank observations, SHA-256 `d65095e54852d27175996b944143c63e1bf0ddc0b64d4f6d6462241259f3f32b`.
2. `Dataset_Typhabysitebytaxon_Calvo_2025.xlsx`, 288 per-taxon records, SHA-256 `b548b141eeb39968e08f3762f9d5eabe8706e984a2bbbdb8a80f78b075e822c0`.

The units are **96 experimental tanks, not 288 independent replicates**; each tank has three nested `TYAN/TYGL/TYLA` taxon records. The published abstract defines these as introduced colonizers *Typha angustifolia* (non-native), *Typha × glauca* (hybrid) and **native *Typha latifolia***. Accordingly, the raw workbook column named `Inv_DW_m2` is **total biomass of the three intentionally introduced colonizer taxa**, *not exclusively non-native invasive species biomass*.

The raw data reconstruct an exact **2 sites × 12 nitrogen input levels × 2 resident-vegetation conditions × 2 tank replicates** factorial design. Source levels are `0, 1.5, 3, 6, 9, 12, 15, 21, 27, 33, 39, 45` g N m⁻² yr⁻¹; all 48 site×nitrogen×resident cells have exactly 2 tanks. Every tank satisfies two original-sheet accounting identities:
- Sum of three taxon-specific DW values = `Inv_DW_m2`.
- `Nat_DW_m2 + Inv_DW_m2 = Inv_Nat_DW_m2`; and `Inv_Nat_DW_m2 + Litter_Stdead_m2 = Total_DW_m2`.

These deterministic checks are useful for data integrity; they **do not verify outcome measurement calibration or authors' analytical code**.

### Predeclared bounded descriptive contrast

For each site, group the same 12 assigned nitrogen levels with equal cell sizes and calculate raw **mean final colonizer biomass** in resident vs bare treatments. The relative percentage reduction `100 × (1−mean_resident/mean_no_resident)` describes these 48 tanks, **not a universal species-richness causal effect**.

| Site ID in deposited tables | No residents, n=24 (mean g/m²) | Residents, n=24 (mean g/m²) | Observed relative reduction | Resident tanks with zero colonizer biomass |
| --- | ---: | ---: | ---: | ---: |
| `ESGR` | **499.567** | **26.629** | **94.67%** | **21/24** |
| `UMBS` | **1100.707** | **324.920** | **70.48%** | **3/24** |

Across the **12 fixed nitrogen strata**, mean resident biomass is lower than mean no-resident biomass in **12/12 at ESGR** and **11/12 at UMBS**. The only sign exception is `UMBS` at `N=45`, where `mean(resident)−mean(no resident) ≈ +123.8 g/m²`; crucially this is **two tanks per condition**, a tiny post-hoc slice with no significance test. **Do not claim reversal** or a proven threshold at high N.

**What the independent check corroborates:** the publication's abstract states native residents generally suppress colonizer biomass, but that the magnitude varies by location and nitrogen. The raw final-biomass contrasts are **consistent** with that description and are demonstrably site-dependent.

**What it does not replicate:** the published full model, block/site interactions, source uncertainty, interannual dynamics, clonal colonization transitions, or effects of species-richness manipulation. A five-season experiment with final endpoint alone cannot be converted into a five-year longitudinal regression. Biomass reflects three introduced taxa including the native *T. latifolia*, which further limits direct comparison with a strictly exotic-invader endpoint.

### Exact reproducible check

```sh
# Download the original versioned ZIP from Zenodo DOI 10.5281/zenodo.14983664.
# Do not modify or rehost its source .xlsx files.
python3 scripts/audit_calvo2025_context.py --zenodo-zip /path/to/Calvo_2025_original.zip
```

This source-hash-pinned **stdlib-only** script verifies both original XLSX SHA values, joins all three taxon rows to each of 96 tanks, checks the two biomass accounting identities, confirms a balanced 2×12×2×2 design, and prints only honest site-level **descriptive** results. No external numerical library, backend, hosted CI, synthetic results or paid provider needed. Any wrong ZIP SHA fails fast.

## 4. Synthesis: what would change the selected three?

| Hypothesis component | Stronger source challenge from R5 | Exact inference boundary |
| --- | --- | --- |
| **Native richness by itself** | Taylor seed treatment enriched whole native food-web structure and taxon identity, not richness alone. Calvo manipulated native **presence** and nitrogen, not native species count. | Neither source identifies `do(number_of_native_species)` holding native biomass, identity, ecosystem context and resource availability controlled. |
| **Establishment versus growth** | Taylor tracks experimentally added zooplankton species over 3 post-release months; Calvo evaluates multi-season final colonizer dry biomass; Petruzzella measures 8-week plant fragment attachment and separately root presence. | Do not pool success rates, final biomass or detection as a common effect size. Time window, unit and even the definition of `native` vs `alien` differ. |
| **Generalizability** | Calvo deposited data show resident-treatment contrasts of 94.67% versus 70.48% in two sites and sizable cross-nitrogen heterogeneity. | Consistent direction across much of the data does not justify a universal richness mechanism, or a precise predicted effect for lakes/river basins. |
| **Selection of better primary paper** | Sperfeld (2010) original abstract reports no biodiversity effect in manipulated phytoplankton, with herbivory and traits more important. Michelan (2013) full original paper has a richness and separate density experiment. Taylor final 2012 paper needs full source. | Prefer an **original, verifiable, diverse** three-paper comparison over merely choosing abstracts that more dramatically oppose one another. |

**Overall hostile verdict:** The selected three still provide the clearest defensible **complete-original-source** comparison across trophic-gradient detection, native food-web manipulation and plant rooting/growth. R5 meaningfully strengthens the *why not overclaim* argument: **resistance is conditional on which community, which invader/colonizer, which nutrient regime, site and endpoint**. The strongest known blocker for a quantitative across-paper causal synthesis remains lack of comparable estimands; additional papers do not fix this.

**Status gates:** historical-expert code provenance = maintained; three main source pins and H/O/C/E = already R4 PASS, unchanged; new Taylor source version = original thesis verified / 2012 journal full-paper parity HOLD; Calvo source & descriptive data QA = VERIFIED / source published inferential model NOT RUN; external scientific independent review = NOT RUN; TIB email = NOT SENT.

## 5. Next test worth effort (not a new feature)

The most decision-changing remaining research task is obtaining the **publisher's final full text** of **Sperfeld et al. (2010)** or **Taylor & Duggan (2012)** (the former has a clean experimental richness gradient and historical expert `Undecided` label; final journal article is currently closed per OpenAlex). Only after confirming experimental units, manipulations, exact inferential results and paper figure/table pins should either replace Lennon or be introduced into the public three-study matrix. A larger, more elaborate UI without that evidence would not improve the task.

The existing app remains intentionally **three studies, static GitHub Pages, no backend, no automation**. Research-only supporting documents and scripts are separate from the concise one-page submission methodology.
