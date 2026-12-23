#!/usr/bin/env python3
"""Check the three study records, extracted tables and links used by the app."""
import csv
import json
import pathlib
import re
from collections import Counter

root = pathlib.Path(__file__).resolve().parents[1]
data = json.loads((root / "data/evidence.json").read_text(encoding="utf-8"))
studies = data["studies"]
assert data["hypothesis"]["id"] == "BR"
assert data["hypothesis"]["exact_text"] == (
    "An ecosystem with high biodiversity is more resistant against non-native species "
    "than an ecosystem with lower biodiversity."
)
assert [s["id"] for s in studies] == ["lennon2003", "dzialowski2007", "petruzzella2018"]
assert len({s["doi"] for s in studies}) == 3
assert [s["evidence_label"] for s in studies] == ["neutral", "supports", "supports"]
pins = {}
for study in studies:
    assert study["pdf"].startswith("https://") and study["doi"].startswith("10.")
    assert study["causalScope"] and study["direction"].lower().startswith(study["evidence_label"])
    assert len(study["caveats"]) >= 3
    for axis in ("measurement", "meaning"):
        assert len(study[axis]) == 2 and all(study[axis])
    for facet in "HOCE":
        assert study[facet].strip() and "**" not in study[facet]
        assert any(p["facet"] == facet for p in study["pins"])
    for pin in study["pins"]:
        assert pin["id"] not in pins and pin["page"] >= 1
        assert all(pin[k] for k in ("section", "locator", "printed", "needle"))
        assert int(pin["printed"].split()[-1]) == pin["page"] + {2003:190, 2007:256, 2018:0}[study["year"]]
        pins[pin["id"]] = pin
assert Counter(p["facet"] for p in pins.values()) == {"H":4, "O":7, "C":7, "E":12}
assert len(pins) == 30
lennon, dzialowski, plant = studies
assert "nutrient" in lennon["H"].lower() and "Shannon" in lennon["E"]
assert lennon["result"]["percent"] == 83 and lennon["result"]["tanks"] == 12
assert "0.065" in lennon["E"] and "0.36" in lennon["E"]
assert "0.05" in dzialowski["O"] and "above" in dzialowski["O"]
assert all(k in dzialowski["E"] for k in ("richness", "biomass", "10.52", "0.005"))
assert dzialowski["result"]["rows"] == [["Depleted", 4, 8], ["Restocked", 0, 8], ["With predators", 0, 8]]
assert "both phosphorus levels (four tanks per level)" in dzialowski["result"]["note"]
assert "Three of the six Utricularia vulgaris monoculture tanks" in plant["derived"]
assert plant["result"]["rows"] == [["Bare sediment",4,6],["Native plants",5,66]]
assert all(k in plant["O"] for k in ("72", "attached", "root formation"))
assert all(k in plant["E"] for k in ("4/6", "5/66", "0.002", "relative growth rate"))
assert all(k in plant["derived"] for k in ("post-hoc", "unblocked", "0.345", "3/24", "2/42 multispecies stands",
    "assumes one in each pair", "16.7% pools the two pairs (2/12)", "All five planted", "Utricularia vulgaris", "do not test the root-formation model"))
assert "0, 1, 2 and 4 species" in plant["E"]
assert any("one four-species assemblage" in c for c in plant["caveats"])
assert any("root presence" in c and "9.25" in c for c in plant["caveats"])
assert pins["P18-E0"]["page"] == 5 and pins["P18-E0"]["needle"] == "only 5"
assert "attached" in pins["P18-E0"]["locator"]
assert pins["P18-E1"]["page"] == 6 and "root formation" in pins["P18-E1"]["locator"]
assert sum(p["facet"] == "E" for p in plant["pins"]) == 6
assert pins["P18-E5"]["page"] == 9 and "allelopathic effects" in pins["P18-E5"]["needle"]
assert data["provenance"]["petruzzella_supplementary_original"]["sha256"] == "533552bf5bf8bdf192d5ea9b7253ab2981de367c3ab5c9a11ae0d5c570cee6dc"
assert "2017-10-17" in data["provenance"]["hi_k_workbook_metadata"]["file_modified_utc"]

with (root / "data/hi_knowledge_annotations.csv").open(encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))
assert [r["study_id"] for r in rows] == [s["id"] for s in studies[:2]]
assert [(s["expert"]["row"],s["expert"]["label"]) for s in studies] == [
    (94,"Questioned"),(56,"Supported"),(None,None)]
for study in studies[:2]:
    row, = [r for r in rows if r["study_id"] == study["id"]]
    assert int(row["excel_row"]) == study["expert"]["row"]
    assert row["expert_label"] == study["expert"]["label"]
    assert row["expert_native_diversity_measure"] == study["expert"]["measure"]
    assert row["expert_outcome_measure"] == study["expert"]["outcome"]

method = (root / "docs/METHODOLOGY.md").read_text(encoding="utf-8")
words = len(re.findall(r"\b[\w-]+\b", method))
assert words < 400, "Check one-page layout after expanding the text"
readme = (root / "README.md").read_text(encoding="utf-8")
assert "AI-assisted tools disclosure" in readme and "ChatGPT" in readme and "Devin CLI" in readme
assert "https://sangtruong.me/ecoaire-freshwater-evidence/" in readme
for page in ("README.md", "docs/RESEARCH.md", "docs/METHODOLOGY.md"):
    path = root / page
    markdown = path.read_text(encoding="utf-8")
    assert r"\n" not in markdown
    for target in re.findall(r'\]\(([^)]+)\)|src="([^"]+)"', markdown):
        url = "".join(target)
        if not url.startswith(("https://", "#")):
            assert (path.parent / url.split("#")[0]).is_file(), (page, url)
print(f"Checked 3 studies, 12 annotations and {len(pins)} source locations. Methodology: {words} words.")
