# How the evidence changes with the question

The [original workbook](https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx) assigns both plankton studies the same two labels, *Number of native species* and *Establishment success*. Lennon tracked the presence of a water flea over six weeks. Dzialowski asked whether its density at the final census exceeded the stocking density.

[Comparison](https://sangtruong.me/ecoaire-freshwater-evidence/#comparison) · [Methodology](METHODOLOGY.md) · [Source locations and hashes](../data/evidence.json)

## Lennon, Smith & Dzialowski (2003) · What did enrichment change?

Lennon and colleagues expected nutrient enrichment to make invasion easier. They divided 24 indoor tanks among three nutrient levels and randomly assigned the invader to four of the eight tanks at each level. They measured zooplankton diversity after enrichment.

The workbook records native species count. The paper does not say whether the authors excluded the invader when calculating zooplankton richness and diversity. The paper’s presence analysis uses Shannon diversity (H′), which weights each taxon by its share of biomass. A single taxon can come to dominate a tank and reduce H′ even if no species disappears. At week five, tanks held four to eight species, and richness showed no significant relation to zooplankton biomass.

The team detected the invader at least once in 83% of inoculated tanks over six weeks. When they found it on a later date, they inferred that it had also been present on earlier dates in that tank. The sample volume rose from 6.4 to 64 L in the final week, making rare animals easier to detect.

The invader occurred more often in communities with higher diversity and lower biomass. That pattern runs counter to the simple diversity prediction. The authors used generalized estimating equations (GEE) to account for the dependence between weekly observations from the same tank. The presence models gave *p* = 0.36 for nutrient category and *p* = 0.065 for Shannon diversity. On page 197 the authors label a time interaction for biomass but print only H′ for diversity. It is unclear which term the H′ value describes. Higher measured total phosphorus and nitrogen predicted less frequent presence later (time interactions *p* = 0.039 and 0.027). The paper reports no corresponding association for invader abundance or biomass.

**Assessment · Neutral for a causal richness effect.** Separate models of correlated predictors cannot isolate a diversity pathway. The authors discuss *Chydorus* dominance, zooplankton biomass and food quality as possible explanations. Several taxa contributed to the composition axis, so the analysis cannot single out *Chydorus*. The workbook labels this study *Questioned* (row 94).

**Source cautions.** Figure 4 and the prose show a decreasing diversity–biomass relationship, although Eq. 3 prints a plus sign. The time × PC1 result is printed as 0.028 in Results and 0.022 in Discussion. The comparison uses neither disputed value to decide direction.

[Question and design, pp. 192–193](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf#page=2) · [Models, p. 194](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf#page=4) · [Results, pp. 196–197, Figs. 2–5 and Table 1](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf#page=6) · [Fig. 6 and alternatives, pp. 198–199](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf#page=8)

## Dzialowski, Lennon & Smith (2007) · What did restocking change?

Dzialowski and colleagues expected *Daphnia lumholtzi* to establish more often where native zooplankton biomass and diversity were low. They also predicted that extra phosphorus would favour establishment and that predators might help the invader indirectly.

All 24 tanks started with filtered water. The team left eight tanks depleted and restocked the other 16 with native zooplankton at about half the source biomass. Half of the restocked tanks also received eight *Notonecta* predators each. Each of the three food webs had four replicate tanks at each of two phosphorus levels, with a common nitrogen target.

The team introduced 15 adult *D. lumholtzi* into each tank of approximately 300 L. To count as established, the population had to exceed its starting density of 0.05 individuals/L at the final census, which included an additional 75 L sample to detect rare animals. The authors describe four weeks of sampling on page 260. Figures 1 and 2 show the last measurements on day 30.

**Assessment · Supports resistance by the resident community.** The invader exceeded the threshold in four of eight depleted tanks, two at each phosphorus level. Neither restocked group recorded any successes (0/8 and 0/8). Page 261 reports the counts for all three groups and the food-web test (*G*² = 10.52, *p* = 0.005). Figure 4 shows the eight depleted tanks individually. Table 1 lists possible scenarios. The published test kept the restocked groups separate. Pooling them gives 0/16.

No establishment advantage was evident for predators or phosphorus. For nutrient supply the authors print *G*² = 0.02 and *p* = 1.0 despite equal observed margins (2/12 each). A [separate calculation](../scripts/reproduce_counts.py) on the pooled 4/8 versus 0/16 counts gives a two-sided Fisher *p* of 0.00659. This comparison pools both phosphorus levels. Only one restocked group received predators, so the pooled test describes the two restocking treatments together. Sparse outcomes limit precision. Restocking also changed biomass and composition, so the effect of richness alone remains unresolved. The workbook labels this study *Supported* (row 56).

[Predictions and treatments, pp. 258–259](https://lennonlab.github.io/assets/publications/Dzialowski_etal_2007.pdf#page=2) · [Criterion and results, pp. 260–261](https://lennonlab.github.io/assets/publications/Dzialowski_etal_2007.pdf#page=4) · [Figs. 2–4 and discussion, pp. 263–264](https://lennonlab.github.io/assets/publications/Dzialowski_etal_2007.pdf#page=7)

## Petruzzella et al. (2018) · Can a fragment form roots yet fail to colonize?

A floating fragment can develop aerial roots. In this experiment, colonization required sediment attachment by at least one of two introduced fragments. The unit was the tank. Each of six blocks contained a bare treatment, four monocultures, six pairs and one four-species mixture. Planted tanks started with eight native shoots. After two weeks the researchers introduced two 15 cm fragments of *Lagarosiphon major* per tank and allowed eight weeks for invasion.

| Response | Published result | Interpretation |
| --- | --- | --- |
| Sediment attachment, p. 5 | 4/6 bare, 5/66 planted, Fisher *p* = 0.002 | Presence of vegetation versus bare sediment |
| Root formation, Fig. 1A | χ² = 9.25, *p* = 0.002 | Root presence declined across richness levels including zero. Floating roots count here. |
| Root dry mass and root-to-shoot ratio, Figs. 1B and 2B | χ² = 11.19, *p* < 0.001 and χ² = 8.87, *p* = 0.002 | Both declined among tanks with roots. This subset can differ across treatments. |
| Shoot dry mass and relative growth rate, Figs. 2A and 2C | *F* = 14.81, *p* < 0.001 and *F* = 11.75, *p* = 0.001 | Both declined with increasing native richness in models fitted to the four tested levels (0, 1, 2 and 4 species). These growth analyses include tanks without roots. |

**Assessment · Supports resistance by native vegetation.** Rooted stands and stands with both rooting types suppressed shoots and relative growth most. The authors discuss canopy barriers and nutrient competition. They describe chemical inhibition as [speculative on page 9](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf#page=9). Among tanks with roots, invader root mass did not consistently differ between rooted and non-rooted stands. The evidence for the functional similarity prediction is therefore mixed.

The four-species community produced more native biomass than the average monoculture (Results, p. 5, and Figs. 3–4). A positive selection effect accounted for most of the increase in native yield. The complementarity effect was slightly negative (Fig. 4). That analysis cannot identify how the native plants suppressed the invader.

**Reconstruction from published totals.** The five planted successes occurred in treatments containing *Utricularia vulgaris*, which declined during the trial. Its monoculture accounts for three (50% of six). Page 5 reports 16.7% with either *Potamogeton* (PU) or *Ceratophyllum* (CU). Applied to each pair, that gives one of six in each. Read as a pooled rate, it gives two of twelve and also allows a 2–0 or 0–2 split. Either reading accounts for all five successes, leaving zero in the four-species treatment by subtraction. The CSV assumes the 1–1 split. This choice affects comparisons by rooting type because only PU contains a rooted native.

**Attachment by native species richness.** The [treatment table](../data/petruzzella2018_treatments.csv) gives the following counts for the 66 planted tanks.

| Native species per tank | Assemblages | Tanks with attachment / tanks tested |
| --- | --- | --- |
| 1 | Four monocultures | 3/24 |
| 2 | Six species pairs | 2/36 |
| 4 | One four-species assemblage | 0/6 |

Pooling the 36 two-species tanks with the six four-species tanks gives 2/42 for multispecies stands. An exploratory two-sided Fisher test comparing those tanks with monocultures (3/24) gives *p* ≈ 0.345. This calculation ignores blocks and tests attachment, so it cannot evaluate the authors’ model of root formation.

Of the 42 multispecies tanks, only 30 combined rooted and non-rooted species. Six repeats of a single four-species community give little basis for generalizing to other combinations.

[Table 1 and methods, pp. 3–4](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf#page=3) · [Results and Table 2, p. 5](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf#page=5) · [Figs. 1–5, pp. 6–8](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf#page=6) · Supplementary figures [S2, aerial roots](https://pmc-oa-opendata.s3.amazonaws.com/PMC5811644.1/Data_Sheet_1.PDF#page=3) · [S3, monocultures](https://pmc-oa-opendata.s3.amazonaws.com/PMC5811644.1/Data_Sheet_1.PDF#page=4) · [S4, pore water](https://pmc-oa-opendata.s3.amazonaws.com/PMC5811644.1/Data_Sheet_1.PDF#page=5) · [S5, water column](https://pmc-oa-opendata.s3.amazonaws.com/PMC5811644.1/Data_Sheet_1.PDF#page=6)

## Implication for evidence retrieval

Petruzzella and colleagues report *p* = 0.002 for sediment attachment (p. 5), root formation (Fig. 1A) and the root-to-shoot ratio among tanks with roots (Fig. 2B). A search for the species and the *p*-value alone cannot distinguish these results. For a question about attachment, a retrieval system needs the tank counts and Fisher test on page 5. The [evidence file](../data/evidence.json) links each outcome to its source so readers can check which test answers their question.

[Reproduce the count comparisons](../scripts/reproduce_counts.py)
