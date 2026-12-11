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
import math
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
    # R6 falsification check: the published three-colonizer sum includes one native taxon.
    # The taxon-code crosswalk follows the species abbreviations in the original
    # Zenodo XLSX and the nomenclature in Calvo et al. (2025) publisher abstract:
    # TYAN = T. angustifolia (non-native), TYGL = T. x glauca (hybrid),
    # TYLA = T. latifolia (native). Taxon ID is NOT native community richness.
    by_tank = {
        key: {row["Species"]: row["DW_m2"] for row in grouped_taxa[key]}
        for key in keys
    }
    labels = [
        ("NONNATIVE_PLUS_HYBRID", ("TYAN", "TYGL")),
        ("T_ANGUSTIFOLIA", ("TYAN",)),
        ("T_X_GLAUCA", ("TYGL",)),
        ("NATIVE_T_LATIFOLIA", ("TYLA",)),
    ]
    for site in ["ESGR", "UMBS"]:
        for label, species in labels:
            stratum_pairs = []
            zeros = {}
            for level in levels:
                groups = {}
                for group in ["No residents", "Residents"]:
                    selected = [
                        sum(by_tank[(r["Site"], int(r["Tank"]))][taxon]
                            for taxon in species)
                        for r in tanks
                        if r["Site"] == site and r["N_level"] == level
                        and r["Competition"] == group
                    ]
                    assert len(selected) == 2
                    groups[group] = statistics.mean(selected)
                stratum_pairs.append((level, groups["No residents"],
                                      groups["Residents"]))
            # Equal stratum sizes make the mean of the 12 cell means equal to
            # the mean of all 24 tanks in each site-by-treatment group.
            no_mean = statistics.mean(v[1] for v in stratum_pairs)
            resident_mean = statistics.mean(v[2] for v in stratum_pairs)
            assert no_mean > 0
            suppression = 100 * (1 - resident_mean / no_mean)
            leave_one_level_out = [
                100 * (1 - sum(row[2] for row in stratum_pairs if row[0] != lev)
                       / sum(row[1] for row in stratum_pairs if row[0] != lev))
                for lev in levels
            ]
            sign_minus = sum(res < bare for _, bare, res in stratum_pairs)
            positive = [(lev, round(res - bare, 3))
                        for lev, bare, res in stratum_pairs if res > bare]
            print(f"TAXON_SPECIFIC {site} {label}: "
                  f"no-resident-mean={no_mean:.3f}; "
                  f"resident-mean={resident_mean:.3f}; "
                  f"descriptive-suppression={suppression:.2f}%; "
                  f"resident-below-bare-at={sign_minus}/12 fixed-N levels; "
                  f"positive-levels={positive}; "
                  f"leave-one-N-out-suppression-range="
                  f"[{min(leave_one_level_out):.2f}%,"
                  f"{max(leave_one_level_out):.2f}%]")
        # At the highest nitrogen dose, decompose the sign of the original
        # three-taxon aggregate rather than treating it as a single invader.
        high = 45.0
        delta = {}
        for sp in ["TYAN", "TYGL", "TYLA"]:
            b = [
                by_tank[(r["Site"], int(r["Tank"]))][sp]
                for r in tanks if r["Site"] == site and
                r["N_level"] == high and r["Competition"] == "No residents"
            ]
            a = [
                by_tank[(r["Site"], int(r["Tank"]))][sp]
                for r in tanks if r["Site"] == site and
                r["N_level"] == high and r["Competition"] == "Residents"
            ]
            assert len(a) == len(b) == 2
            delta[sp] = statistics.mean(a) - statistics.mean(b)
        total_delta = sum(delta.values())
        original_total = {
            group: statistics.mean([
                r["Inv_DW_m2"] for r in tanks
                if r["Site"] == site and r["N_level"] == high
                and r["Competition"] == group
            ])
            for group in ["No residents", "Residents"]
        }
        assert abs(total_delta -
                   (original_total["Residents"] -
                    original_total["No residents"])) < 1e-6
        print(f"TAXON_N45_DECOMPOSITION {site}: "
              f"TYAN={delta['TYAN']:+.3f}, "
              f"TYGL={delta['TYGL']:+.3f}, "
              f"TYLA_NATIVE={delta['TYLA']:+.3f}, "
              f"NONNATIVE_PLUS_HYBRID={delta['TYAN']+delta['TYGL']:+.3f}, "
              f"ALL_THREE={total_delta:+.3f} g/m², "
              "2 tanks per group (descriptive only)")
    print("R6_TAXON_GUARD_PASS: unpooled taxa preserve native-vs-introduced "
          "distinction and exact aggregate reconciliation")
    # R7 outcome audit: final biomass is a two-part observable,
    # P(measured biomass > 0) * E(measured biomass | > 0).
    # It is NOT directly the probability of ever establishing; the study's
    # supplied dataset is a single final-harvest table, not a time series.
    # The cutoffs below are illustrative threshold SENSITIVITY values,
    # NOT documented measurement detection limits.
    thresholds = (0.0, 0.1, 1.0, 10.0)
    combined = {}
    for site in ("ESGR", "UMBS"):
        for condition in ("No residents", "Residents"):
            eligible = [
                r for r in tanks
                if r["Site"] == site and r["Competition"] == condition
            ]
            assert len(eligible) == 24
            alien_hybrid = [
                by_tank[(r["Site"], int(r["Tank"]))]["TYAN"]
                + by_tank[(r["Site"], int(r["Tank"]))]["TYGL"]
                for r in eligible
            ]
            all_three = [
                r["Inv_DW_m2"]
                for r in eligible
            ]
            assert all(math.isfinite(y) and y >= 0 for y in alien_hybrid)
            positive = [y for y in alien_hybrid if y > 0]
            npos = len(positive)
            prevalence = npos / len(alien_hybrid)
            conditional_mean = statistics.mean(positive) if positive else 0.0
            unconditional_mean = statistics.mean(alien_hybrid)
            assert abs(unconditional_mean - prevalence * conditional_mean) < 1e-8
            native_only = sum(
                everything > 0 and alien == 0
                for everything, alien in zip(all_three, alien_hybrid)
            )
            threshold_counts = [
                (limit, sum(v > limit for v in alien_hybrid))
                for limit in thresholds
            ]
            combined[(site, condition)] = (
                prevalence, conditional_mean, unconditional_mean, native_only
            )
            print(
                f"R7_TWO_PART {site} {condition}: "
                f"final-positive={npos}/24; native-only-final-positive={native_only}/24; "
                f"mean-all={unconditional_mean:.3f}; "
                f"mean-given-positive={conditional_mean:.3f} g/m²; "
                f"thresholds={threshold_counts}"
            )
        control = combined[(site, "No residents")]
        exposed = combined[(site, "Residents")]
        assert control[0] > 0 and control[1] > 0 and control[2] > 0
        presence_ratio = exposed[0] / control[0]
        positive_size_ratio = exposed[1] / control[1]
        mean_ratio = exposed[2] / control[2]
        assert abs(presence_ratio * positive_size_ratio - mean_ratio) < 1e-12
        print(
            f"R7_TWO_PART_FACTORIZATION {site}: "
            f"positive-share-ratio={presence_ratio:.4f}; "
            f"conditional-size-ratio={positive_size_ratio:.4f}; "
            f"mean-ratio={mean_ratio:.4f}; "
            "ARITHMETIC_ONLY, NOT causal mediation"
        )
    assert combined[("ESGR", "Residents")][0] == 3 / 24
    assert combined[("UMBS", "Residents")][0] == 19 / 24
    assert combined[("UMBS", "Residents")][3] == 2
    assert combined[("ESGR", "Residents")][3] == 0
    print("R7_TWO_PART_AUDIT_PASS: final-positive and conditional biomass "
          "separated; 2 UMBS tanks are native-only positives among the "
          "original three added-colonizer taxa.")
    print("INTERPRETATION: descriptive final biomass only; NO source mixed-model re-fit, "
          "NO p-value, NO native-richness treatment effect, NO generalization to all freshwater.")
    print("CALVO_2025_CONTEXT_AUDIT_PASS")


if __name__ == "__main__":
    main()
