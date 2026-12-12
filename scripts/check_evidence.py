#!/usr/bin/env python3
"""Fail-closed structural and provenance checks (scientific inference reviewed separately)."""
import csv,json,pathlib,re
root=pathlib.Path(__file__).resolve().parents[1]
d=json.loads((root/"data/evidence.json").read_text())
studies=d["studies"]
assert d["hypothesis"]["id"]=="BR"
assert len(studies)==3 and {s["id"] for s in studies}=={"lennon2003","dzialowski2007","petruzzella2018"}
assert len({s["doi"] for s in studies})==3
assert all(s["doi"].startswith("10.") and s["pdf"].startswith("https://") for s in studies)
assert all(s["evidence_label"] in {"supports","contradicts","neutral"} for s in studies)
ids=set()
for s in studies:
 assert s["H"].strip() and s["O"].strip() and s["C"].strip() and s["E"].strip()
 assert all("**" not in s[k] for k in ["H","O","C","E"]),"Plain-text study fields must not contain raw Markdown bold markers"
 assert len(s["caveats"])>=3
 for facet in "HOCE":assert any(x["facet"]==facet for x in s["pins"]),(s["id"],facet)
 for p in s["pins"]:
  assert p["id"] not in ids and p["page"]>=1 and p["needle"] and p["printed"] and p["locator"] and p["section"]
  ids.add(p["id"])
assert {s["expert"]["row"] for s in studies if s["expert"]["row"] is not None}=={56,94}
new=next(s for s in studies if s["id"]=="petruzzella2018")
assert new["expert"]["row"] is None and new["expert"]["label"] is None
assert "root presence/formation" in new["E"].lower() and "72" in new["O"]
assert "attached" in new["O"].lower() and "root" in new["O"].lower()
assert "distinct outcome" in new["E"].lower() and "attached" in new["E"].lower()
assert "p=0.345" in new["E"] and "not fig.1a" in new["E"].lower()
assert any(x["id"]=="P18-E0" and "ATTACHED" in x["locator"] for x in new["pins"])
assert any(x["id"]=="P18-E1" and "PRESENCE/FORMATION" in x["locator"] for x in new["pins"])
assert d["provenance"]["petruzzella_supplementary_original"]["sha256"]=="533552bf5bf8bdf192d5ea9b7253ab2981de367c3ab5c9a11ae0d5c570cee6dc"
assert len(ids)==21 and len([p for p in new["pins"] if p["facet"]=="E"])==5
assert any(p["id"]=="P18-E0" and p["page"]==5 and p["needle"]=="only 5" for p in new["pins"])
assert "4/6" in new["E"] and "5/66" in new["E"] and "p=0.345" in new["E"]
assert "all five planted" in new["E"].lower() and "utricularia vulgaris" in new["E"].lower()
assert any(x["id"]=="P18-E0" and "U-containing" in x["locator"] for x in new["pins"])
assert "2017-10-17" in d["provenance"]["hi_k_workbook_metadata"]["file_modified_utc"]
assert any("one four-species assemblage" in x.lower() for x in new["caveats"])
assert "nutrient" in studies[0]["H"].lower() and studies[0]["evidence_label"]=="neutral"
assert "richness" in studies[1]["E"].lower() and "biomass" in studies[1]["E"].lower()
rows=list(csv.DictReader((root/"data/hi_knowledge_annotations.csv").open(newline="")))
assert {int(r["excel_row"]) for r in rows if r["selection_status"]=="selected"}=={56,94}
assert [r["study_id"] for r in rows if r["selection_status"]!="selected"]==["gu2014"]
method=(root/"docs/METHODOLOGY.md").read_text()
words=len(re.findall(r"\b[\w-]+\b",method))
assert words<600,f'methodology exceeds one-page word budget: {words}'
readme=(root/"README.md").read_text()
assert "AI-assisted tools disclosure" in readme and "ChatGPT" in readme
assert "independent scientific review NOT RUN" in (root/"docs/RESEARCH.md").read_text()
print(f'STRUCTURAL_PASS: {len(studies)} studies × 4 H/O/C/E facets, {len(ids)} exact source pins, selected expert rows 56/94; methods {words} words')
