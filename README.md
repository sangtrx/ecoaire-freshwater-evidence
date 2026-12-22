# What counts as resistance to invasion?

**[Open the interactive comparison](https://sangtruong.me/ecoaire-freshwater-evidence/)** · [One-page methodology](docs/METHODOLOGY.md) · [Study notes](docs/RESEARCH.md)

Two experiments introduced the same water flea species into freshwater tanks. In one, a single detection counted as evidence of presence. In the other, the population had to exceed its starting density after four weeks. The [Hi-Knowledge workbook](https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx) groups both outcomes under *Establishment success*.

The [biotic resistance hypothesis](https://v2020.hi-knowledge.org/invasion-biology/) predicts that more biodiverse ecosystems resist invasion more effectively. The three studies show why evidence that a resident community impedes invasion can still leave the effect of species richness unresolved.

## Explore the comparison

1. Under **Evidence**, compare the two water flea experiments. Switch to **Operationalization** to see what each team changed and measured. **Hypothesis** and **Context** give the predictions and experimental conditions. On a narrow screen, use the year links to jump between studies.
2. In **Interpret**, switch between **Measurement** and **Meaning**. A larger water sample can improve detection. Requiring population growth changes what counts as success.
3. Open **Sources** and select Petruzzella and **E**. Page 5 and Figure 1A both report *p* = 0.002. One concerns attachment to sediment, the other root formation. A fragment can grow roots while it floats.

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

## Data and sources

- The [study records](data/evidence.json) link 12 H/O/C/E summaries (four per paper) to 30 source references. A passage can inform more than one summary. The [plant supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC5811644.1/Data_Sheet_1.PDF#page=3) shows aerial roots.
- [Expert annotations](data/hi_knowledge_annotations.csv) preserve workbook rows 94 (*Questioned*) and 56 (*Supported*). The 2018 paper appeared after this workbook snapshot. The app gives a separate assessment for each study.
- [Plant treatment counts](data/petruzzella2018_treatments.csv) distinguish counts reported directly from those reconstructed from percentages. The [study notes](docs/RESEARCH.md) explain which totals are unchanged if two events are allocated differently.

## Run locally

The app uses [HTML](index.html), [CSS](styles.css) and [JavaScript](app.js). From the repository root, run the commands below with Python 3.9 or later. Open `http://localhost:8000/` while the server runs.

```sh
python3 scripts/check_evidence.py
python3 scripts/reproduce_counts.py
python3 -m http.server 8000
```

<details>
<summary>Check the source files and page references</summary>

Save the three linked PDFs in table order in an `originals` directory. Name them `Lennon_2003_Oikos.pdf`, `Dzialowski_2007_BiologicalInvasions.pdf` and `Petruzzella_2018_Frontiers.pdf`. Save the supplement as `Data_Sheet_1.PDF` and the workbook as `Hi-K_Biotic_resistance.xlsx`. The PDF check requires Poppler’s `pdftotext`.

```sh
python3 scripts/check_source_pins.py --pdf-dir originals --supplementary-pdf originals/Data_Sheet_1.PDF
python3 scripts/check_workbook_snapshot.py --xlsx originals/Hi-K_Biotic_resistance.xlsx
```

These checks compare file hashes, source passages and workbook fields. Read values embedded in figures directly from the charts. If your PDF reader ignores page links, use the printed page and figure shown in **Sources**.

</details>

## AI-assisted tools disclosure

I used OpenAI ChatGPT (GPT-6 and GPT-6.3 Astra) to find and annotate papers, challenge interpretations, write and edit the code and documentation, and test the interface. I used Devin CLI (SWE-2 Flash Medium) to review the annotations against text extracted from the papers. The application runs in the browser without AI calls.
