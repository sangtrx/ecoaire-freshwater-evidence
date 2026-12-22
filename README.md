# What counts as resistance to invasion?

**[Open the interactive comparison](https://sangtruong.me/ecoaire-freshwater-evidence/)** · [One-page methodology](docs/METHODOLOGY.md) · [Study notes](docs/RESEARCH.md)

The [Hi-Knowledge biotic resistance hypothesis](https://v2020.hi-knowledge.org/invasion-biology/) predicts that more biodiverse ecosystems resist non-native species more effectively. Two freshwater experiments on the same water flea received different expert verdicts. One tracked whether the invader appeared in samples. The other required its population to exceed the initial density after four weeks.

**The difference matters.** Resident communities can impede invasion even when the contribution of species richness alone remains uncertain. The plant experiment shows how easily outcomes can be confused within a single paper. A floating fragment can grow roots before it reaches the sediment.

## Explore the comparison

1. Start with **E · Evidence**. Read the outcome above each result and the scope of the assessment below it. The bars show proportions of tanks within that experiment.
2. Choose **H · Hypothesis**, **O · Operationalization** or **C · Context** to compare predictions, treatments and experimental conditions.
3. In **Interpret**, switch from **Measurement** to **Meaning**. Then open **Sources**, select Petruzzella and **E**, and compare page 5 with Figure 1A on page 6. Both report *p* = 0.002 for different outcomes.

## The three studies

| Publication | Experimental contrast | What counted as success? |
| --- | --- | --- |
| Lennon, Smith & Dzialowski (2003). [Invasibility of plankton food webs along a trophic state gradient](https://lennonlab.github.io/assets/publications/Lennon_etal_2003.pdf). *Oikos* 103, 191–203. DOI 10.1034/j.1600-0706.2003.12260.x | Three nutrient levels. Resident diversity was measured. | Detection or inferred presence over six weeks. |
| Dzialowski, Lennon & Smith (2007). [Food web structure provides biotic resistance against plankton invasion attempts](https://lennonlab.github.io/assets/publications/Dzialowski_etal_2007.pdf). *Biological Invasions* 9, 257–267. DOI 10.1007/s10530-006-9030-8 | Three food webs at two phosphorus levels. Richness and biomass changed together. | Final density above 0.05 individuals/L. |
| Petruzzella, Manschot, van Leeuwen, Grutters & Bakker (2018). [Mechanisms of Invasion Resistance of Aquatic Plant Communities](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2018.00134/pdf). *Frontiers in Plant Science* 9, 134. DOI 10.3389/fpls.2018.00134 | Bare sediment and eleven plant assemblages. | Sediment attachment for colonization. Root formation and growth were assessed separately. |

## Interface

![Desktop comparison with the three outcome definitions and within-study results](screenshots/desktop-comparison.png)

<details>
<summary>Mobile evidence view</summary>

<img src="screenshots/mobile-comparison.png" width="390" alt="Mobile comparison with evidence selected and the nutrient experiment in view">

</details>

## Sources and reproducibility

- [Evidence and source locations](data/evidence.json) contains all twelve H/O/C/E annotations, the displayed outcomes, study-specific limits, PDF pages and source checksums. The [plant supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC5811644.1/Data_Sheet_1.PDF#page=3) shows aerial roots.
- [Extracted expert annotations](data/hi_knowledge_annotations.csv) preserve rows 94 (*Questioned*) and 56 (*Supported*) of the [original workbook](https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx). The 2018 study appeared later. The app assesses each claim separately.
- [Reconstructed plant counts](data/petruzzella2018_treatments.csv) distinguish published totals from an assumed split of two successes between two species pairs. [Supporting analyses](docs/AUDITS.md) document exploratory calculations and study selection. The original tank-level data for the three studies were unavailable for model refitting.

The static app uses [HTML](index.html), [CSS](styles.css) and [JavaScript](app.js). Serve the repository root over HTTP so the browser can load the local JSON. No build step, account or API key is needed.

```sh
python3 scripts/check_evidence.py
python3 -m http.server 8000
# Open http://localhost:8000/
```

<details>
<summary>Verify the original publications and workbook</summary>

Download the three linked PDFs in table order into a directory called originals. Name them Lennon_2003_Oikos.pdf, Dzialowski_2007_BiologicalInvasions.pdf and Petruzzella_2018_Frontiers.pdf. Save the supplement as Data_Sheet_1.PDF and the workbook as Hi-K_Biotic_resistance.xlsx in the same directory. Run with Python 3 and Poppler’s pdftotext.

```sh
python3 scripts/check_source_pins.py --pdf-dir originals --supplementary-pdf originals/Data_Sheet_1.PDF
python3 scripts/check_workbook_snapshot.py --xlsx originals/Hi-K_Biotic_resistance.xlsx
python3 scripts/audit_dzialowski_2007_uncertainty.py --original-pdf originals/Dzialowski_2007_BiologicalInvasions.pdf
python3 scripts/audit_petruzzella_colonization.py --original-pdf originals/Petruzzella_2018_Frontiers.pdf
```

The scripts check file identity, text locations and selected calculations. Values printed inside figures require visual inspection. If a PDF reader ignores page links, follow the printed page or figure shown in Sources.

</details>

## AI-assisted tools disclosure

OpenAI ChatGPT (GPT-6, including GPT-6.3 Astra) assisted with literature searches, reading and annotating papers, scientific critique, code, documentation and browser tests. Devin CLI (SWE-2 Flash Medium) reviewed the annotations against the papers’ extracted text. The study notes distinguish published results from calculations on extracted counts. The app runs entirely in the browser and makes no AI calls.
