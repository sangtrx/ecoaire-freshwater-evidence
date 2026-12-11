#!/usr/bin/env python3
"""Read-only external-validation audit for Calvo et al. (2025) original Zenodo files.

This is a descriptive, site- and nitrogen-aware re-tabulation of the final
biomass data, NOT a reproduction of the paper's statistical model and NOT an
analysis of the three primary EcoAIRE selected papers. The three intentionally
introduced Typha taxa include native T. latifolia: never label their SUM as
biomass of exotic invaders only.

Requires only Python stdlib; original data are supplied by user via --zenodo-zip.
DOI: https://doi.org/10.5281/zenodo.14983664 (CC BY 4.0).
"""
import argparse
import collections
import hashlib
import io
import pathlib
import re
import statistics
import xml.etree.ElementTree as ET
import zipfile

SOURCE_SHA256 = "99412e87dabe15de23a5539c3e96755cfc5f42e1f9d66d4b4bb48321580e3643"
TANK_XLSX_SHA256 = "d65095e54852d27175996b944143c63e1bf0ddc0b64d4f6d6462241259f3f32b"
TAXON_XLSX_SHA256 = "b548b141eeb39968e08f3762f9d5eabe8706e984a2bbbdb8a80f78b075e822c0"
XML_NS = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def read_xlsx_bytes(raw):
    """Read cell values from the original one-sheet .xlsx without altering it."""
    with zipfile.ZipFile(io.BytesIO(raw)) as workbook:
        shared = []
        if "xl/sharedStrings.xml" in workbook.namelist():
            root = ET.fromstring(workbook.read("xl/sharedStrings.xml"))
            shared = [
                "".join(node.text or "" for node in si.iter("{" + XML_NS["x"] + "}t"))
                for si in root.findall("x:si", XML_NS)
            ]
        root = ET.fromstring(workbook.read("xl/worksheets/sheet1.xml"))
        rows = []
        for r in root.findall(".//x:sheetData/x:row", XML_NS):
            cells = {}
            for c in r.findall("x:c", XML_NS):
                value_node = c.find("x:v", XML_NS)
                if value_node is None:
                    continue
                value = value_node.text or ""
                if c.get("t") == "s":
                    value = shared[int(value)]
                elif c.get("t") not in ("inlineStr", "str"):
                    try:
                        value = float(value)
                    except ValueError:
                        pass
                col = re.match(r"^[A-Z]+", c.get("r", "")).group()
                cells[col] = value
            rows.append(cells)
    assert len(rows) >= 2, "Original workbook missing rows"
    headings = rows[0]
    assert len(set(headings.values())) == len(headings), "Duplicate columns"
    return [{headings[k]: v for k, v in r.items() if k in headings} for r in rows[1:]]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--zenodo-zip", required=True, type=pathlib.Path)
    args = parser.parse_args()
    raw = args.zenodo_zip.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SOURCE_SHA256, "SOURCE_SHA_MISMATCH"
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        parts = {}
        for info in z.infolist():
            if info.filename.endswith(".xlsx"):
                data = z.read(info)
                if "Totalbiomassbytank" in info.filename:
                    assert hashlib.sha256(data).hexdigest() == TANK_XLSX_SHA256
                    parts["tank"] = read_xlsx_bytes(data)
                elif "Typhabysitebytaxon" in info.filename:
                    assert hashlib.sha256(data).hexdigest() == TAXON_XLSX_SHA256
                    parts["taxa"] = read_xlsx_bytes(data)
    assert set(parts) == {"tank", "taxa"}, "EXPECTED_WORKBOOKS_MISSING"
    tanks, taxa = parts["tank"], parts["taxa"]
    assert len(tanks) == 96 and len(taxa) == 288
    levels = [0.0, 1.5, 3.0, 6.0, 9.0, 12.0, 15.0, 21.0, 27.0, 33.0, 39.0, 45.0]
    assert set(float(r["N_level"]) for r in tanks) == set(levels)
    assert {r["Site"] for r in tanks} == {"ESGR", "UMBS"}
    assert {r["Competition"] for r in tanks} == {"Residents", "No residents"}
    keys = [(r["Site"], int(r["Tank"])) for r in tanks]
    assert len(set(keys)) == 96, "DUPLICATE_TANK"
    balanced = collections.Counter((r["Site"], r["N_level"], r["Competition"]) for r in tanks)
    assert len(balanced) == 48 and set(balanced.values()) == {2}, "DESIGN_CELL_IMBALANCE"
    grouped_taxa = collections.defaultdict(list)
    for r in taxa:
        grouped_taxa[(r["Site"], int(r["Tank"]))].append(r)
    assert set(grouped_taxa) == set(keys), "TAXON_TANK_JOIN_ERROR"
    assert all({t["Species"] for t in rows} == {"TYAN", "TYGL", "TYLA"}
               for rows in grouped_taxa.values()), "MISSING_TAXA"
    for r in tanks:
        k = (r["Site"], int(r["Tank"]))
        assert abs(sum(t["DW_m2"] for t in grouped_taxa[k]) - r["Inv_DW_m2"]) < 1e-5, ("TAXON_SUM_FAIL", k)
        assert abs(r["Inv_DW_m2"] + r["Nat_DW_m2"] - r["Inv_Nat_DW_m2"]) < 1e-5, ("BIOMASS_SUM_FAIL", k)
        assert abs(r["Inv_Nat_DW_m2"] + r["Litter_Stdead_m2"] - r["Total_DW_m2"]) < 1e-5, ("TOTAL_BIOMASS_FAIL", k)

    print("CALVO_2025_SOURCE_PASS: exact Zenodo original ZIP and both xlsx hashes match")
    print("UNIT_CONTRACT: 96 experimental TANKS; 288 taxon rows are repeated within tank")
    print("RESPONSE_CONTRACT: summed added Typha colonizers includes NATIVE T. latifolia")
    print("DESIGN_PASS: 2 sites × 12 nitrogen levels × 2 resident conditions × 2 tanks = 96")
    for site in ["ESGR", "UMBS"]:
        means = {}
        for group in ["No residents", "Residents"]:
            vals = [r["Inv_DW_m2"] for r in tanks
                    if r["Site"] == site and r["Competition"] == group]
            assert len(vals) == 24
            mean = statistics.mean(vals)
            means[group] = mean
            zeros = sum(v == 0 for v in vals)
            print(f"SITE_GROUP {site} {group}: n=24; mean={mean:.3f} g/m²; "
                  f"median={statistics.median(vals):.3f}; zeros={zeros}/24")
        suppress = 100 * (1 - means["Residents"] / means["No residents"])
        assert means["No residents"] > 0
        print(f"SITE_DESCRIPTIVE {site}: suppression_vs_no_residents={suppress:.2f}%")
        negative = 0
        positive_levels = []
        for level in levels:
            a = [r["Inv_DW_m2"] for r in tanks if r["Site"] == site and
                 r["N_level"] == level and r["Competition"] == "No residents"]
            b = [r["Inv_DW_m2"] for r in tanks if r["Site"] == site and
                 r["N_level"] == level and r["Competition"] == "Residents"]
            assert len(a) == len(b) == 2
            diff = statistics.mean(b) - statistics.mean(a)
            negative += int(diff < 0)
            if diff > 0:
                positive_levels.append((level, round(diff, 3)))
        print(f"SITE_NITROGEN {site}: resident-minus-no mean <0 at "
              f"{negative}/12 N levels; positive-levels={positive_levels}")
    print("INTERPRETATION: descriptive final biomass only; NO source mixed-model re-fit, "
          "NO p-value, NO native-richness treatment effect, NO generalization to all freshwater.")
    print("CALVO_2025_CONTEXT_AUDIT_PASS")


if __name__ == "__main__":
    main()
