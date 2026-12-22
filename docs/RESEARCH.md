# How the evidence changes with the question

Both plankton papers appear under *Number of native species* and *Establishment success* in the [original workbook](https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx). In the first experiment the authors tracked the presence of a water flea. In the second they required its population to exceed its initial density. The shared labels hide that difference.

[Comparison](https://sangtruong.me/ecoaire-freshwater-evidence/#comparison) · [Methodology](METHODOLOGY.md) · [Source locations and hashes](../data/evidence.json)

## Lennon, Smith & Dzialowski (2003) · What did enrichment change?

The authors expected enrichment to make invasion easier. They varied nutrients in 24 indoor tanks. Twelve received the invader, four per nutrient level. Random assignment is described for the invader within levels. The authors measured native diversity after the nutrient intervention. The workbook codes species count. The presence analysis uses Shannon diversity (H′), which weights each taxon by its share of biomass. A change in dominance can change H′ even if the species count stays the same. Week-five richness ranged from four to eight species and had no significant relation to resident biomass.

The paper reports detection in 83% of inoculated tanks at some point in six weeks. A subsequent detection led the authors to infer presence on earlier dates. Sampling increased from 6.4 to 64 L in the final week. Consequently, the recorded presence series mixes detection and inference. Weekly observations from one tank are dependent.

The invader occurred more often in communities with higher diversity and lower biomass. That pattern runs counter to the simple diversity prediction. The authors used generalized estimating equations (GEE) to account for repeated observations within tanks. The presence models gave *p* = 0.36 for nutrient category and *p* = 0.065 for Shannon diversity. On page 197 the authors label a time interaction for biomass but print only H′ for diversity. It is unclear which term the H′ value describes. Higher measured total phosphorus and nitrogen predicted less frequent presence later (time interactions *p* = 0.039 and 0.027). The categorical treatment and measured concentrations answer different questions. The paper reports no corresponding association for invader abundance or biomass.

**Assessment · Neutral for a causal richness effect.** Separate models of correlated predictors cannot isolate a diversity pathway. The authors discuss *Chydorus* dominance, resident biomass and food quality. Their composition axis also loads on other taxa. Historical row 94 is *Questioned*.

**Source cautions.** Figure 4 and the prose show a decreasing diversity–biomass relationship, although Eq. 3 prints a plus sign. The time × PC1 result is printed as 0.028 in Results and 0.022 in Discussion. The comparison uses neither disputed value to decide direction.

[Question and design, pp. 192–193](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf#page=2) · [Models, p. 194](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf#page=4) · [Results, pp. 196–197, Figs. 2–5 and Table 1](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf#page=6) · [Fig. 6 and alternatives, pp. 198–199](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf#page=8)

## Dzialowski, Lennon & Smith (2007) · What did restocking change?

The authors predicted easier establishment with lower resident biomass and diversity, indirect facilitation by predation, and facilitation by phosphorus enrichment. All 24 tanks received filtered water. Eight remained depleted. Eight received native zooplankton at about half the source biomass. The remaining eight received the same zooplankton plus eight *Notonecta* predators per tank. Each food web had four replicates at each of two phosphorus levels, with a common nitrogen target.

Each tank received 15 adult *Daphnia lumholtzi* in approximately 300 L. The initial density was 0.05 individuals/L. Establishment required a density **above** that level at the week-four census. The authors collected an additional 75 L sample then. A single positive detection below the threshold would fail this test.

**Assessment · Supports resistance by the resident community.** Four of eight depleted tanks passed, two at each phosphorus level. Neither restocked group did (0/8 and 0/8). Page 261 reports the food-web test (*G*² = 10.52, *p* = 0.005). Combining the two restocked groups gives 0/16. The published test retained all three food webs. Table 1 describes possible scenarios. The observed counts come from the Results text and Figure 4.

No establishment advantage was evident for predators or phosphorus. For nutrient supply the authors print *G*² = 0.02 and *p* = 1.0 despite equal observed margins (2/12 each). A [separate calculation](../scripts/reproduce_counts.py) on the pooled 4/8 versus 0/16 counts gives a two-sided Fisher *p* of 0.00659. This comparison ignores the phosphorus and predator strata. Sparse outcomes limit precision. Restocking also changed biomass and composition, so the effect of richness alone remains unresolved. Historical row 56 is *Supported*.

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

The 29.2% excess over average monoculture biomass concerns **native yield**. Its positive selection component and slightly negative complementarity component describe that yield. They do not isolate the mechanism behind invader suppression.

**Reconstruction from published totals.** The five planted successes occurred in treatments containing *Utricularia vulgaris*, which declined during the trial. Its monoculture accounts for three (50% of six). Page 5 reports 16.7% with either *Potamogeton* (PU) or *Ceratophyllum* (CU). Applied to each pair, that gives one of six in each. Read as a pooled rate, it gives two of twelve and also allows a 2–0 or 0–2 split. Either reading accounts for all five successes, leaving zero in the four-species treatment by subtraction. The CSV assumes the 1–1 split. This choice affects comparisons by rooting type because only PU contains a rooted native.

**Attachment by native species richness.** The [treatment table](../data/petruzzella2018_treatments.csv) gives the following counts for the 66 planted tanks.

| Native species per tank | Assemblages | Tanks with attachment / tanks tested |
| --- | --- | --- |
| 1 | Four monocultures | 3/24 |
| 2 | Six species pairs | 2/36 |
| 4 | One four-species assemblage | 0/6 |

Pooling the 36 two-species tanks with the six four-species tanks gives 2/42 for multispecies stands. The exploratory two-sided Fisher comparison with monocultures (3/24) gives *p* ≈ 0.345. It ignores blocks and concerns attachment. It cannot evaluate the authors’ root-formation model.

Of the 42 multispecies tanks, only 30 combined rooted and non-rooted species. Six repeats of a single four-species community give little basis for generalizing to other combinations.

[Table 1 and methods, pp. 3–4](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf#page=3) · [Results and Table 2, p. 5](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf#page=5) · [Figs. 1–5, pp. 6–8](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf#page=6) · [Supplementary Figs. 2–5](https://pmc-oa-opendata.s3.amazonaws.com/PMC5811644.1/Data_Sheet_1.PDF#page=3)

## Implication for evidence retrieval

A query about attachment should return the counts and Fisher test from page 5. A query about root formation should return Figure 1A. Both report *p* = 0.002. Matching a species, paper and number would still allow the wrong answer. The [evidence file](../data/evidence.json) stores the question, treatment, response, context and source locations together so that a reader can check that distinction.

[Reproduce the count comparisons](../scripts/reproduce_counts.py)
