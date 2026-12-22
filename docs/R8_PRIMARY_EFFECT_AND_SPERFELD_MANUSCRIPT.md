# R8 — Primary-paper effect uncertainty and the strongest richness counterexample

**TIB EcoAIRE Ref. 44/2026, 12 December 2026 (ICT).** This is an **internal critical research audit**, not an independent specialist's approval. The target of the assignment is a **transparent comparison of three published freshwater papers with H/O/C/E and original-paper source anchors**, not a universal proof of biotic resistance. Retain Lennon et al. (2003), Dzialowski et al. (2007), and Petruzzella et al. (2018) in the concise web app; do not convert this scientific report into a fourth study card or a lengthy one-page methodology.

## 1. Pre-committed comparison question and construct validity

Original Hi-Knowledge BR proposition: **“An ecosystem with high biodiversity is more resistant against non-native species than an ecosystem with lower biodiversity.”** The implied causal target would be an intervention **increasing native species richness while holding community identity, biomass, trophic structure, invader identity, propagule introduction and environment appropriately comparable**, followed by a clearly defined *invasion outcome*.

That is **not** the treatment-outcome pair identified by every experiment. Keep separate:

| Published primary paper | What was intervened on | What was recorded as invasion outcome | Most defensible inference |
| --- | --- | --- | --- |
| **Lennon, Smith & Dzialowski 2003**, *Oikos* 103:191–203, DOI [10.1034/j.1600-0706.2003.12260.x](https://doi.org/10.1034/j.1600-0706.2003.12260.x) | **Nutrients/trophic state** of native zooplankton mesocosms; richness, biomass and dominant competitor co-changed | Repeated *D. lumholtzi* detection/presence over **6 weeks**, varying with trophic state | Higher Shannon diversity was associated with **more**, not less, invader detection in the experiment; **not** an isolated causal benefit/harm of richness. The authors emphasized the competitor *Chydorus sphaericus*. |
| **Dzialowski, Lennon & Smith 2007**, *Biological Invasions* 9:257–267, DOI [10.1007/s10530-006-9030-8](https://doi.org/10.1007/s10530-006-9030-8) | Three resident **food-web** treatments (LZ/AZ/AZ+predator) crossed with two phosphorus levels; LZ depletion changes native **richness, biomass and identity jointly** | 4-week final *D. lumholtzi* density **greater than 0.05 individuals/L (initial 15 adults per 300-L mesocosm)** | Provides source-supported **food-web treatment effect** with resident community, **not** a unique species-count effect. |
| **Petruzzella et al. 2018**, *Frontiers in Plant Science* 9:134, DOI [10.3389/fpls.2018.00134](https://doi.org/10.3389/fpls.2018.00134) | **Native macrophyte presence, species/functional identity and assemblage composition**, including unevenly represented richness levels | **Substrate-attached** root colonization 8 weeks after fragment introduction, separately from **any root presence/formation** and conditional plant dry mass | Very strong **native-plants vs bare sediment** contrast; isolated native richness effect remains unresolved, especially when native biomass and rooted functional identity vary. |

**No legitimate common effect size** exists between repeat-detection, a sustained final zooplankton growth threshold and plant substrate attachment, even when all are described colloquially as “invasion success.” The two Kansas plankton papers share researchers, invader, source facility and aspects of method; do not count them as **independent multi-system replication**.

## 2. Dzialowski (2007) — direct original PDF and bounded exact inference

**Author manuscript of record inspected:** [original article PDF, 11 pages](https://lennonlab.github.io/assets/publications/Dzialowski_etal_2007.pdf), SHA-256 **`232d7d78d118cca3de7a990d1e80f3d0411b76e4f6aabc1712feea3c4eb34360`**. Source Methods **printed p.260 (PDF page 4)** defines a tank as established only if the invader is sampled **at a density greater than its initial 0.05/L**, indicating both increase when rare and persistence at the final 4-week time point. The authors took a larger **75-L final sample** to increase sensitivity for rare species, but reporting is still **sample-based**, not perfect knowledge of all possible organisms.

Source Results **printed p.261 (PDF page 5)** and Table 1 were read as page images, not just extracted text: *D. lumholtzi* established in **4/8 LZ tanks** (two in each phosphorus level) and **0/16 AZ+IP tanks**. Authors' original multivariate **G²=10.52, p=0.005** for food web; phosphorus **p=1.0** for invasion establishment in this sample. They explicitly state native zooplankton diversity and biomass both changed and could not separately identify which caused the resistance (Discussion printed p.264, PDF page 8).

### Separate transparent numerical check (not the paper's model)

Define **tank-level four-week establishment probability** `p_LZ` and `p_AZ/IP` in each pooled treatment class. The difference in observed proportions is **4/8 - 0/16 = +0.50**. A conditional **two-sided Fisher exact test** on the collapsed `[4,4;0,16]` table gives `p=70/10626=0.00658762`. A 95% **Newcombe–Wilson score confidence interval** for the difference between two independent binomial proportions is **[+0.155637, +0.784784]**, or +15.6 to +78.5 percentage points. This is a **confidence interval under a binomial model**, not a source-blocked causal-transport interval.

**Why this is a sensitivity audit, not re-fitting G²:** The published original analysis used a **multiple-factor contingency table** across three food-web classes and phosphorus. Pooling AZ and AZ+predator collapses **two distinct interventions** and marginalizes phosphorus; it changes the comparison/estimand. Our exact p is not a cross-check of the original multi-factor formula's implementation, only of a separately defined source-grounded 2×2 contrast.

**Small-sample endpoint-status sensitivity** (hypothetical deviations from the published classification, NOT accusations of lab mismeasurement):

| Hypothetical established counts, LZ vs AZ+IP | Risk difference | Two-sided Fisher p |
| --- | ---: | ---: |
| Observed **4/8 vs 0/16** | **+0.5000** | **0.006588** |
| One fewer LZ established: **3/8 vs 0/16** | +0.3750 | 0.027668 |
| One more AZ+IP established: **4/8 vs 1/16** | +0.4375 | 0.027668 |
| **Both** reclassified: **3/8 vs 1/16** | +0.3125 | **0.090909** |

This demonstrates that a modest number of hypothetical endpoint reclassifications can change an arbitrary `p<0.05` declaration in the small tank sample; it does **not** demonstrate any actual misclassification or invalidate the measured effect. The observed contrast and considerable uncertainty should be discussed together. **Phosphorus `p=1.0` is a failure to reject an effect for this test, not proof that nutrient supply is irrelevant across ecological settings.**

Runnable source-grounded stdlib analysis: `python3 scripts/audit_dzialowski_2007_uncertainty.py --original-pdf ORIGINAL_Dzialowski_2007.pdf`. It verifies the **original SHA-256** and relevant paper text, evaluates the full conditional hypergeometric sample space and Newcombe Wilson interval, and evaluates named hypothetical count changes. Deliberate source corruption must fail the SHA guard. No tank-level raw observations are manufactured.

## 3. Independent conceptual counterexample: Sperfeld manuscript versus final paper

**Final published article bibliographic evidence (abstract only):** Sperfeld, Schmidtke, Gaedke & Weithoff (2010), *Oecologia* 163:997–1010, [DOI 10.1007/s00442-010-1594-4](https://doi.org/10.1007/s00442-010-1594-4), PubMed [20213148](https://pubmed.ncbi.nlm.nih.gov/20213148/). The **final-publisher PDF remains inaccessible** via checked legal source routes, so its printed figure/table results have **NOT** been visually audited. The original Hi-Knowledge historical workbook codes this as **Undecided**, not a post hoc Supported/Questioned reinterpretation.

**New contemporaneous primary research artifact, distinct from final journal version:** Andrea Schmidtke's **2009 University of Potsdam PhD dissertation**, [original text indexed via CiteSeerX](https://citeseerx.ist.psu.edu/document?doi=97beb1b7407b749b555f131461c61aaaadbef245&repid=rep1&type=pdf), **Chapter IV (thesis printed pp.81–108)** reproduces a **Sperfeld–Schmidtke–Weithoff–Gaedke prepublication manuscript labeled “submitted, Oecologia.”** We inspected **indexed text** of Methods (printed pp.86–88), Results (89–91), Discussion (94–95), Table 1 (98) and available extracted figure captions. Direct original PDF download returned **HTTP 429** from a redirected archive and the PDF screenshot service also failed. Therefore **source file SHA, full visual figure checks and published-version parity remain NOT VERIFIED**. Treat observations below as **version-specific manuscript evidence**, not a completed audit of the final 2010 paper.

### Why this is the strongest countermechanism screen so far

- **Initial richness intervention:** at fixed phosphorus **80 μg P/L**, the submitted manuscript assembled native phytoplankton communities by randomly choosing **3, 4 or 6** of a source pool of **10 species**, **10 replicate microcosms per richness level** with an introduced grazer; an additional **10** four-species microcosms ran without grazer (chapter printed pp.87–88). Thus, unlike Lennon, intended species richness itself was manipulated rather than merely associated with nutrients.
- **Attrition/cross-contamination:** the grazer *Brachionus calyciflorus* went extinct in **13** grazer-treated microcosms, with only **2** successful re-inoculations at day 21; the grazer stock unintentionally introduced *Chlamydomonas reinhardtii* to some resident communities. Other resident taxa went extinct before the day-14 invasion attempt. Hence **initial assigned richness (3/4/6)** and **realized day-14 richness/H′** differ, and persistent grazing is **not** completely controlled by intention to add the grazer. These are major analytical distinctions (Chapter IV Methods, printed p.87).
- **Outcome definition:** continuous **log₂(invader biomass day36 / day14)** for *Cryptomonas* and *Cylindrospermopsis*; nondetection uses a detection-limit replacement, **not** an establishment success count such as Dzialowski's >0.05/L. This prevents a pooled cross-paper establishment probability.
- **Text-indexed manuscript results:** both invaders showed **no detected linear trend with realized richness** (`Cryptomonas p=0.89`, `C. raciborskii p=0.18`, Chapter IV printed pp.90–91); this is consistent with published final abstract's statement that richness was not the key driver. **But Shannon H′ is a different construct from species count:** for *Cryptomonas*, its univariate positive association (`p=0.013, R²≈0.20`) persisted as a **small positive association** in a stepwise model with grazing and competitive identity (`p=0.035`, source authors attribute ~6% variance). That modest positive relationship is **not** evidence that greater richness protects the community, nor robust causal evidence for H′ given stepwise selection/multiple testing. `C. raciborskii` did not show this H′ trend.
- **Interpretation:** the manuscript argues that grazing persistence and dominant resident **functional identity** (especially *Ankistrodesmus gracilis* and *Chlamydomonas reinhardtii*) can reverse which of the two invaders gains biomass. The original final-paper abstract agrees at the **high-level** (nutrients, herbivory and functional traits, rather than simple richness, dominate), but no claim of identical analysis tables or numeric results across versions is permitted.

**Scientific decision:** move Sperfeld from "abstract-only" to "**prepublication full-text indexed / substantive Methods-and-Results screened, final journal PDF unverified**." It is **not** automatically a candidate for replacing an original-three study because the submitted manuscript's version-specific Results, graph annotations, experimental attrition and original published article parity still need checking. This is a more honest evidence level than either treating it as read or ignoring the original manuscript entirely.

## 4. Adversarial synthesis and stop rule

**Important alternatives to the simple “more biodiversity ⇒ less invasion” claim:**
- **Resident abundance/biomass** instead of native species number (Dzialowski joint intervention).
- **Composition and competitor identity** instead of number (Lennon *Chydorus*, Sperfeld *Ankistrodesmus/Chlamydomonas*, Petruzzella rooted competitive plants).
- **Predation/grazing** and its extinction/persistence, strongly invader-trait-dependent (Sperfeld).
- **Resource supply** and background nutrient gradients (Lennon and Sperfeld), affecting both native diversity and exotic responses.
- **Choice of denominator/outcome:** repeat detections, four-week density threshold, root attachment, root formation, continuous log biomass ratio all have different meanings and time horizons; source data cannot justify synthesizing one numerical “biotic-resistance coefficient.”

**What would change the public three-paper selection:** a confirmed **publisher's final** Sperfeld 2010 or Taylor & Duggan 2012 original article PDF with article-specific figure/table text, experimental unit, and version parity. If it supplies a cleaner controlled richness counterexample and a verifiable source pin, then compare replacing the less-direct Lennon 2003 design while still ensuring meaningful context diversity. Until then, the three **verified original published papers** remain the defensible screening set.

**Verification-status ledger:**

| Gate | Status |
| --- | --- |
| Three currently selected original published papers, source PDFs and H/O/C/E | **PASS** under previous independent source-pin checks, with new 2007 bounded exact inference |
| Dzialowski author-hosted published original PDF, visual pages 4–5 and checksum | **PASS**; source exact table values, definition and 95% model-based interval derived |
| Sperfeld dissertation Chapter IV original prepublication text | **PROVISIONAL INDEXED-TEXT REVIEW**; no exact binary SHA or full figures; final published journal paper **HOLD** |
| Dzialowski/Sperfeld original raw replicate data or full inferential model replication | **NOT DONE** |
| Independent scientific peer or separate qualified reviewer | **NOT RUN** |
| Employer-facing applicant approval and screening email | **NOT SENT / HOLD** |

**Research boundary:** All p-values and interval endpoints in the Dzialowski reanalysis are **new calculations** from published group counts. Prepublication manuscript values are **as represented in the indexed 2009 dissertation text**. They are not substituted for results of the final published 2010 article. No unverified source PDF, infographic, code execution or independent reviewer was invented.
