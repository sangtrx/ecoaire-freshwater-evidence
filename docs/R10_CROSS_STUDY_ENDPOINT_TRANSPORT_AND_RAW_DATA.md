# R10 — Biotic resistance is not the same estimand across papers

**TIB EcoAIRE screening task, Ref. 44/2026 · 12 December 2026 (ICT).**

**Decision:** Keep the currently verified three primary H/O/C/E studies (**Lennon 2003; Dzialowski 2007; Petruzzella 2018**) in the public app **for this research revision**. The full, original **Petruzzella et al. (2020)** published paper and its accessible **48-tank, six-block Dryad dataset** are a crucial **source-verified adversarial counterexample to generalization** from Petruzzella 2018, not an automatic proof of effect reversal or a fourth app card. **Michelan et al. (2013)** is a newly elevated and fully published **eligible alternative** with an expert-annotated row despite an inconsistent original habitat field. Deciding to replace one of the three should be made on a clear selection rationale, not because the newest source produces a dramatic p-value contrast. **No independent specialist scientific review has occurred.**

## 1. What does the original Petruzzella 2018 versus 2020 comparison actually show?

These studies have overlapping authors, similar *questions* and deliberately similar *invasion-outcome wording*, but **different taxa, greenhouse/outdoor environments, years and experimental designs**. All sources below were checked against actual publisher PDF binaries, not just secondary abstracts.

| Pre-specified distinction | **Petruzzella et al. (2018), *Frontiers in Plant Science*** | **Petruzzella et al. (2020), *Scientific Reports*** |
| --- | --- | --- |
| DOI / source | [10.3389/fpls.2018.00134](https://doi.org/10.3389/fpls.2018.00134); publisher PDF SHA-256 `040d0b6e491dc700a1f53ee16345f00ab85f6be80d1f3956907c5024397cfd87` | [10.1038/s41598-020-62660-1](https://doi.org/10.1038/s41598-020-62660-1); **publisher's 10-page PDF** SHA-256 `85392eb65cf320b509e1474901583d62846c25441ae19ca8929aefe7cc766683` |
| Experimental ecology | Netherlands summer 2016, *indoor greenhouse* | Rio de Janeiro, Brazil, 2017, *outdoor covered* mesocosms |
| Original invasive taxon | *Lagarosiphon major* | *Hydrilla verticillata* |
| Different native assemblages | 4 native species, rooted/non-rooted functional groups | 3 native species: *Cabomba furcata*, *Egeria densa*, *Utricularia foliosa* |
| Original treatment design | **12** combinations (1/4/6/1 unique compositions at richness 0/1/2/4), **6 tanks each** | **8** combinations (1/3/3/1 at richness 0/1/2/3), **6 tanks each** in **randomized complete blocks** |
| Physical mesocosm and starting native density | 10-L buckets, 8 native fragments per native-planted tank | 20-L buckets, 12 native fragments per native-planted tank |
| Invader exposure | **2** short *Lagarosiphon* fragments per tank, about 8-week follow-up | **2** short *Hydrilla* fragments per tank, about 8-week follow-up |
| Binary outcome (comparable definition but different biology) | At least one invader fragment with roots attached to **sediment**; not mere root formation | At least one invader fragment with roots attached to **sediment** |
| Bare treatment | **4/6** colonized (66.7%) | **5/6** colonized (83.3%) |
| Any native-planted treatment | **5/66** colonized (7.6%) | **38/42** colonized (90.5%) |
| Authors' inference | Source attached-colonization Fisher **p=.002** | Source attached-colonization Fisher **p=.503** |
| Independent simple two-sided exact Fisher from published counts | `p=.001626355` | `p=.50320270` |

**Crucial interpretation:** The two published *sediment-attached colonization* contrasts have radically different magnitude, despite closely corresponding endpoint definitions. The **planted-minus-bare** observed risk difference is **−0.590909** (2018) versus **+0.071429** (2020), a raw across-study contrast of **+0.662338 (66.2 percentage points)**. This contrast is **descriptive only**: geographic setting, invasive and native species, volume, water source, and experiment year changed jointly. It is **not** a randomized test of tropical versus temperate climates, a robust meta-analytic interaction or proof that native plants *cause increased colonization in Brazil*. The 2020 within-study difference is not significant; with only six bare tanks, uncertainty is important.

**Do not make a misleading claim about the native genus U:** 2018 native `U` was ***Utricularia vulgaris***, whereas 2020 source `U` means ***Utricularia foliosa***—a **different species**. They are both non-rooted, but "U causes invasion across both experiments" would be a serious identity error. R9's all-five-native-planted-attachments-in-U finding is **specific to the 2018 treatments**.

## 2. Exact original Dryad dataset: genuinely new R10 evidence

**Original dataset DOI:** [10.5061/dryad.ksn02v71w](https://doi.org/10.5061/dryad.ksn02v71w), public **Dryad version 2 (26 June 2020)**, original file `Petruzzella_et_al_SciRep_RawData.xlsx` of **20,976 bytes**, source-reported **SHA-256 `382cf7cf0e968601ba33fe32217b7f83fa05fd6929c3fe0ae73d3eab15f5bfcd`**, confirmed byte-for-byte after downloading the normal **public version archive**. The enclosing retrieved ZIP was **21,245 bytes** with SHA `edd8fcf7c047d5344e195adbdad3ae6505c53d43643888de2c1260a70d8241b6`. We retain the originals read-only on BigLinux (not in GitHub).

- **Experimental unit:** one mesocosm. The data contain **exactly 48** uniquely identified `Block × Treatment` observations: each of **six blocks has exactly one** of the eight treatments `Bare,C,E,U,CE,CU,EU,CEU`. Source richness 0/1/2/3 represented by **6/18/18/6** tanks. No missing numeric harvest outcomes in those 48 records; the Excel worksheet also contains **blank formatted rows** that are explicitly excluded, not treated as experiments.
- **Original codebook:** sheet 1 defines `InvRoot`, `InvShoot`, `InvRoot_Shoot`, `InvRGR`, `InvBiomass`, `NatBiomass`, and `U=Utricularia foliosa`. All 48 records exactly satisfy `InvRoot+InvShoot=InvBiomass` and `InvRoot/InvShoot=InvRoot_Shoot` within floating-point tolerance.
- **Raw-data parity with publisher p.3:** mean invader root biomass is **53.546%** lower with native plants (paper rounds **53.5%**), shoots **27.508%** (**27.5%**), root:shoot **42.723%** (**42.7%**), and RGR **18.946%** (**18.9%**). These are ratio-of-group-mean reductions, **not** the experimental effect of one extra species.
- **Figure 2 directly reproducible:** from **all 48 source tanks**, source simple OLS of final total invader biomass on native biomass yields `y=-0.0318294 × native_biomass + 0.2387413`, `t=-4.37655`, `R²=0.29398`; author Figure 2 visually reports the rounded line `y=-0.03x+0.24` and `t=-4.38`. This is an **independent numeric reproduction** of the plotted bivariate fit, **not** the author's blocked GLMM or causal mediation.
- **Sensitivity excluding all six bare tanks:** a naive unblocked OLS among the 42 planted tanks gives native biomass slope **−0.024255**, `t=-2.6810`, `R²=0.1523`; do **not** use this as a substitute for the authors' mixed-effects inference or conclude an identified effect of post-treatment community biomass. The six source blocks each have a positive *bare-minus-average-planted* final biomass difference, but that is only a bounded descriptive observation.
- **Essential data availability limit:** the original Dryad workbook has **biomass at final harvest, NOT the tank-level binary attached-colonization outcomes**. The counts `5/6` and `38/42` come from the **published Results p.3**, not a falsely reconstructed Dryad column. The 2018 binary counts come from its **published Results p.5**; the original 2018 tank-by-block dataset is unavailable here.

**New conceptual audit from the actual 2020 Table 1 (publisher PDF physical p.2):**

| Author's mixed-effects growth outcome | Test including bare sediment (richness 0) | Test restricted to existing native plant assemblages |
| --- | ---: | ---: |
| Root DW | **p<0.001** | **p=0.171** |
| Shoot DW | **p=0.026** | **p=0.633** |
| Root:shoot | **p=0.004** | **p=0.238** |
| RGR | **p=0.031** | **p=0.825** |

Source Figure 1 directly labels solid (including bare) versus dashed (excluding bare) lines; both Table 1 and Figure 1 were independently **visually inspected**. Adding `richness=0` confounds the **presence of any native community** with an increment in richness among **already planted** communities. **Evidence of a significant contrast that includes 0 is not proof of an isolated effect for increasing richness from 1→2→3.** Equally, failure to reject among planted groups is **not** proof that the causal effect must equal zero. The raw file does not permit us to assert the source authors' mixed-effect estimates were fully replicated; only the Figure 2 simple fit and arithmetic reductions were replicated.

## 3. Another qualified published candidate, Michelan et al. (2013)

**Paper:** Michelan, Thomaz & Bini (2013), *Native Macrophyte Density and Richness Affect the Invasiveness of a Tropical Poaceae Species*, *PLOS ONE* 8:e60004, [DOI 10.1371/journal.pone.0060004](https://doi.org/10.1371/journal.pone.0060004). Original publisher **8-page PDF** SHA-256 `49a5eeff0d80efe09c825734d63851198009897169d644ccdb1178224dd4b690`; original Methods, Results, Table 1 and Figure 2 **physically visually inspected** on p.2–5.

- **Freshwater evidence in primary source:** native aquatic macrophytes and freshwater *Urochloa arrecta* were grown in **water-filled greenhouse trays** in Brazil, not in terrestrial grassland. Native richness was nominally varied at **0,1,3,5 species** in **60 trays** (`5` bare, `15` monoculture, `30` 3-species, `10` 5-species), with native density fixed at **15 individuals in planted trays**. A **separate 85-tray density experiment** varied abundance across five native species and used distinct native species identity effects. Invader performance endpoints included sprout length, shoot and root dry mass after approximately 75 days.
- **Original published Table 1:** multivariable richness coefficient is negatively associated with sprout length (`p=.015`) and root dry mass (`p=.026`), but **not shoot dry mass** (`p=.657`), with native biomass and multiple interaction terms also in the model. Authors excluded one large outlier from their main results, reporting qualitatively similar findings with it included. **Do not describe the richness term as a fully independent clean causal effect** because the 5-species level is one composition replicated ten times, species composition is not orthogonally assigned, and the regressions contain biomass and interactions.
- **Previously missed expert provenance:** The original **Hi-Knowledge Biotic Resistance workbook row 117** records `Michelan, T; Thomaz, S; Bini, L`, year `2013`, title matching publisher, and historical expert label **`Supported`**, with `Native species number` / `Biomass of exotic species` constructs (the workbook field actually reads *Number of native species*). However, workbook **habitat field AF is `Terrestrial`**, while the original publisher paper unambiguously studies **freshwater aquatic macrophytes in water-filled greenhouse trays**. This is a **source-to-metadata categorization discrepancy**, not authorization to overwrite or silently recode the historical expert annotation. The original workbook dated before the 2018/2020 papers cannot supply an expert classification for those later papers.
- **Scientific selection value:** Michelan is demonstrably a **published, source-inspected, expert-annotated freshwater candidate**, contrary to any prior filtering that relied exclusively on the sheet's `AF=Freshwater` field. It deserves priority over Gu (2014), whose final survey-level regression cannot be reconstructed from only printed site aggregates. This *does not itself require* a fourth primary study card.

## 4. Study-trio selection decision, without arbitrary scores

| Candidate three-study set | What it improves | What it sacrifices or confounds | R10 status |
| --- | --- | --- | --- |
| **Current: Lennon 2003 + Dzialowski 2007 + Petruzzella 2018** | Historical *Questioned* and *Supported* expert labels, nutrient-mediated plankton detection versus manipulated food web establishment versus plant fragment attachment; full original PDFs/pins and publicly verified H/O/C/E already exist | Two Kansas plankton experiments share invader, research group and possibly methods; 2018 has partial richness/composition confounding | **KEEP, no rushed replacement** |
| **Lennon 2003 + Michelan 2013 + Petruzzella 2018** | Preserves an original expert *Questioned* label, adds a distinct tropical richness-and-density program and its *Supported* label, reduces repeated Kansas Daphnia overlap | Drops Dzialowski's cleanest *4/8 versus 0/16* community-manipulation establishment endpoint; plant system dominates two slots; new pin/QA work required | **Qualified candidate for selective replacement, not yet approved** |
| **Lennon 2003 + Michelan 2013 + Petruzzella 2020** | Contrasts resource-driven observational richness, independently varied aquatic richness/density, and a directly audited 48-tank tropical raw-data experiment with no within-planted richness signal | Replaces **two** validated source cases and risks loss of the 2018 direct attached-colonization reference as a main case; 2020 still differs in invader and habitat | **Candidate only, no automatic rewrite** |
| **Dzialowski 2007 + Petruzzella 2018 + Petruzzella 2020** | Strongest matched-endpoint comparison for plant **attachment** and contrasting quantified community effects, plus plankton establishment endpoint | 2018/2020 share several authors/protocol features; no historical *Questioned* example, two similar plant systems | **Candidate only** |

**R10 recommendation:** The strongest immediate outcome is a **source-verified, raw-data-supported challenge to overgeneralization**, not a disruptive swap of the delivered three-study app. Keep original source-labeled contrast **until a new full three-paper evidence matrix and independent reviewer explicitly justify improved coverage**; make Michelan 2013 a qualified replacement candidate, and the 2020 paper the best original-publisher external validity check for the 2018 case. The extra paper is preserved **in supporting research docs only**, so the public submission remains exactly three studies as required.

## 5. Reproducible verification and inferential limits

**Original files retained read-only on authorized BigLinux host:**
- `/srv/ai/artifacts/ecoaire-2455-20261211/primary/r10_rivals/Petruzzella_2020_ScientificReports_original.pdf`
- `/srv/ai/artifacts/ecoaire-2455-20261211/primary/r10_rivals/Petruzzella_2020_Dryad_v2_RawData_original.xlsx`
- `/srv/ai/artifacts/ecoaire-2455-20261211/primary/papers/Petruzzella_2018_Frontiers.pdf`
- `/srv/ai/artifacts/ecoaire-2455-20261211/primary/papers/Michelan_2013_PLOS_original.pdf`

```sh
python3 scripts/audit_petruzzella2020_crossstudy.py \
  --publisher-2020 /path/to/Petruzzella_2020_ScientificReports_original.pdf \
  --dryad-xlsx /path/to/Petruzzella_2020_Dryad_v2_RawData_original.xlsx \
  --publisher-2018 /path/to/Petruzzella_2018_Frontiers.pdf
```

This **stdlib-only, fully read-only** audit checks publisher binary SHA, Dryad XLSX version 2 SHA, original printed p.2/p.3/p.5 text anchors, codebook taxon identity, all 48 source tank identities and balance, biomass arithmetic, four source growth reductions, numeric reproduction of publisher Figure 2, and both original published attached-colonization 2×2 counts. **It does not recover unavailable 2018 raw tank data, 2020 per-tank colonization indicators, source randomization logs, fit the publisher blocked GLMMs or identify climate, diversity or plant biomass causality.**

**Scientific gates:** Publisher original 2018 and 2020 PDFs **VERIFIED**; Dryad original raw XLSX all **48/48** tanks **VERIFIED**, Figure 2/means **REPRODUCED**; Michelan 2013 publisher original and historical expert workbook label **VERIFIED**; published 2020 root-attachment sample counts **VERIFIED FROM PAPER** but tank-level labels **NOT AVAILABLE IN DRYAD**; between-experiment causal attribution **NOT IDENTIFIED**; qualified independent ecological reviewer **NOT RUN**; employer submission email **NOT SENT** pending candidate approval.
