# Candidate exclusion audit — Gu et al. (2014)

**Source:** Gu, Luo, Xu, Ma, Mu, Luo & Hu (2014). *Species diversity defends against the invasion of Nile tilapia (Oreochromis niloticus)*. *Knowledge and Management of Aquatic Ecosystems* 414:07. DOI [10.1051/kmae/2014018](https://doi.org/10.1051/kmae/2014018). Historical Hi-K biotic-resistance workbook row **71**, expert code **Supported** (not automatically our conclusion).

## Why this is not a primary comparison study in the final app

Gu's paper is explicitly about **already established** Nile tilapia and measures field-catch mass fraction and short-term experimental growth, so it offered an attractive invasion-*phase* contrast. However, the publisher's direct full-PDF URL returned HTTP 403 from the BigLinux test host. Source full-text indexed content including original article pages 07p3–07p9 was inspected, but no locally rehashed PDF could be preserved for this study. More importantly, a published-data consistency check was not resolvable using the aggregate information reported in the paper.

### Printed site aggregates (article pp. 07p5–07p6)

Using the paper's five sites in the **stated order**, the article gives richness **59/51/48/32/25**, mean total catches **51.50/40.50/72.48/192.77/325.93 kg**, and mean Nile tilapia catches **28.93/8.26/2.21/4.68/4.08 kg**. The source data transcribed (not independently acquired field samples) are in [CSV](../data/gu2014_published_site_aggregates.csv). We calculate:

```text
R_site = mean tilapia catch / mean total catch
log(R_site) = intercept + slope × species richness
slope = +0.101713; R² = 0.800214; n = 5
```

The authors report a **negative** relationship for their Figure 3 five-site analysis, `F=254.8, p=0.001, R²=0.988`. **These are not necessarily the same estimands.** Their regression may have used the mean of survey-level ratios, whereas our diagnostic uses the ratio of published mean catches. In general `mean(A/B) ≠ mean(A)/mean(B)`. The 16 raw survey ratios and exact intermediate aggregation are not available from the cited passages. Consequently this **cannot** establish a paper error; it establishes that the reported five-site model cannot be reproduced from these printed mean values using this reconstruction.

The candidate was excluded on a conservative **source-verification and inferential clarity** rule, not because it is disproven. The paper's lab growth result remains part of the screening notes, not the selected three-study causal evidence matrix. Its 1–5 experimental richness levels include the invader (0–4 native fish species), and each of seven 450-L mesocosms contains three 150-L systems; independence and species-identity allocation require care.

### Deterministic replay

```sh
python3 scripts/audit_gu2014_site_summaries.py
```

Output is **only a ratio-of-printed-means diagnostic**, not a reanalysis or verification of Figure 3. Source references: original article *Methods* 07p3–07p4 (survey design and ratio), *Results* 07p5–07p6 (five means, richness, F/R²), *Figure 3* 07p6, *Figure 6* 07p8. Raw publisher PDFs are not redistributed.

## Replacement choice

**Petruzzella et al. (2018), DOI [10.3389/fpls.2018.00134](https://doi.org/10.3389/fpls.2018.00134)** was selected because its complete primary-source PDF is accessible and checksummed; 72 greenhouse freshwater mesocosms explicitly vary native plant assemblage richness/functional identity; rooting and short-term growth endpoints show a different biological interpretation of invasion success; and its authors and organisms differ from the two Daphnia plankton studies. The original Hi-K expert workbook predates this 2018 paper and provides no historical expert label for it.
