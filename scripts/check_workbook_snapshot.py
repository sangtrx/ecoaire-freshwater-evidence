"""Compare the two extracted plankton records with the original Excel sheet."""

import argparse
import csv
import hashlib
import json
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
NS = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "dc": "http://purl.org/dc/terms/"}


def sheet_rows(book):
    shared = ET.fromstring(book.read("xl/sharedStrings.xml"))
    strings = ["".join(t.text or "" for t in si.findall(".//x:t", NS))
               for si in shared.findall("x:si", NS)]
    sheet = ET.fromstring(book.read("xl/worksheets/sheet1.xml"))
    for row in sheet.findall(".//x:sheetData/x:row", NS):
        values = {}
        for cell in row.findall("x:c", NS):
            text = cell.findtext("x:v", namespaces=NS)
            if text is not None:
                column = cell.get("r").rstrip("0123456789")
                values[column] = strings[int(text)] if cell.get("t") == "s" else text
        yield int(row.get("r")), values


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--xlsx", required=True, type=Path)
    args = parser.parse_args()
    data = json.loads((DATA / "evidence.json").read_text(encoding="utf-8"))
    digest = hashlib.sha256(args.xlsx.read_bytes()).hexdigest()
    assert digest == data["hypothesis"]["workbook_sha256"], "Workbook checksum mismatch"
    meta = data["provenance"]["hi_k_workbook_metadata"]
    with zipfile.ZipFile(args.xlsx) as book:
        modified = ET.fromstring(book.read("docProps/core.xml")).findtext("dc:modified", namespaces=NS)
        assert modified == meta["file_modified_utc"]
        first = ET.fromstring(book.read("xl/workbook.xml")).find(".//x:sheet", NS)
        assert first.get("name") == "Relevant papers"
        rows = dict(sheet_rows(book))

    latest = max(int(r["B"]) for r in rows.values() if r.get("B", "").isdigit())
    assert latest == meta["latest_article_year_observed_in_relevant_papers"] == 2015
    studies = {s["id"]: s for s in data["studies"]}
    assert studies["petruzzella2018"]["year"] > latest
    with (DATA / "hi_knowledge_annotations.csv").open(encoding="utf-8") as f:
        annotations = list(csv.DictReader(f))
    assert {int(r["excel_row"]) for r in annotations} == {56, 94}
    for entry in annotations:
        n = int(entry["excel_row"])
        original = rows[n]
        study = studies[entry["study_id"]]
        assert original["B"] == entry["year"] == str(study["year"])
        assert original["C"].casefold() == study["title"].casefold()
        assert original["E"] == entry["expert_label"] == study["expert"]["label"]
        assert original["F"] == entry["expert_native_diversity_measure"] == study["expert"]["measure"]
        assert original["G"] == entry["expert_outcome_measure"] == study["expert"]["outcome"]
        assert original["AF"] == "Freshwater"
        print(f"Row {n}  {original['C']}  ({original['E']})")
    print(f"Latest publication year in this workbook: {latest}")


if __name__ == "__main__":
    main()
