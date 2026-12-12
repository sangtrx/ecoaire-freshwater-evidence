#!/usr/bin/env python3
"""R10: immutable 2018/2020 macrophyte-source audit and 2020 original raw-data check.

Public original author data: https://doi.org/10.5061/dryad.ksn02v71w
Published sources: https://doi.org/10.1038/s41598-020-62660-1
                   https://doi.org/10.3389/fpls.2018.00134

The original 2020 Dryad XLSX has *final biomass outcomes only*. The published
colonization counts must be read from the two original PDFs, never fabricated
from the source XLSX. This script does NOT re-fit the authors' blocked GLMMs.
Requires Python stdlib and pdftotext; original binaries are never modified.
"""
import argparse
import collections
import hashlib
import io
import math
import pathlib
import re
import statistics
import subprocess
import xml.etree.ElementTree as ET
import zipfile

SHA_2020_PDF = "85392eb65cf320b509e1474901583d62846c25441ae19ca8929aefe7cc766683"
SHA_2020_XLSX = "382cf7cf0e968601ba33fe32217b7f83fa05fd6929c3fe0ae73d3eab15f5bfcd"
SHA_2018_PDF = "040d0b6e491dc700a1f53ee16345f00ab85f6be80d1f3956907c5024397cfd87"
N = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
TREATMENT_RICHNESS = {
    "Bare": 0, "C": 1, "E": 1, "U": 1,
    "CE": 2, "CU": 2, "EU": 2, "CEU": 3,
}


def original_bytes(path, expected, header):
    raw = path.read_bytes()
    assert raw.startswith(header), ("NOT_ORIGINAL_FORMAT", path)
    assert hashlib.sha256(raw).hexdigest() == expected, ("SOURCE_SHA_FAIL", path)
    return raw


def original_pdf_text(path, page, layout=False):
    cmd = ["pdftotext"]
    if layout:
        cmd.append("-layout")
    else:
        cmd.append("-raw")
    cmd.extend(["-f", str(page), "-l", str(page), str(path), "-"])
    result = subprocess.run(cmd, capture_output=True, text=True,
                            check=True, timeout=20)
    return " ".join(result.stdout.lower().split())


def read_original_workbook(raw):
    """Read source XLSX XML; do not trust spreadsheet declared dimensions."""
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        shared_root = ET.fromstring(z.read("xl/sharedStrings.xml"))
        shared = [
            "".join(node.text or "" for node in si.iter("{" + N["x"] + "}t"))
            for si in shared_root.findall("x:si", N)
        ]
        description = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
        details = " ".join((shared[int(c.find("x:v", N).text)]
                            for c in description.findall(".//x:sheetData/x:row/x:c", N)
                            if c.get("t") == "s" and c.find("x:v", N) is not None))
        assert "Utricularia foliosa" in details and "InvBiomass" in details
        root = ET.fromstring(z.read("xl/worksheets/sheet2.xml"))
        rows = []
        for row in root.findall(".//x:sheetData/x:row", N):
            entry = {}
            for cell in row.findall("x:c", N):
                value_node = cell.find("x:v", N)
                if value_node is None:
                    continue
                value = value_node.text
                if cell.get("t") == "s":
                    value = shared[int(value)]
                else:
                    try:
                        value = float(value)
                    except ValueError:
                        pass
                col = re.match(r"^[A-Z]+", cell.get("r", "")).group()
                entry[col] = value
            rows.append(entry)
    headers = rows[0]
    data = []
    for row in rows[1:]:
        if not isinstance(row.get("A"), float):
            # Original source includes trailing blank-formatted rows.
            assert not isinstance(row.get("B"), str), ("NON_NUMERIC_BLOCK", row)
            continue
        assert "B" in row
        data.append({headers[k]: v for k, v in row.items() if k in headers})
    return data


def ols_simple(x, y):
    n = len(x)
    assert n > 3 and len(y) == n
    mx, my = statistics.mean(x), statistics.mean(y)
    xx = sum((v - mx) ** 2 for v in x)
    xy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    assert xx > 0
    slope = xy / xx
    intercept = my - slope * mx
    resid = [b - (intercept + slope * a) for a, b in zip(x, y)]
    sse = sum(v ** 2 for v in resid)
    t = slope / math.sqrt((sse / (n - 2)) / xx)
    r2 = 1 - sse / sum((v - my) ** 2 for v in y)
    return slope, intercept, t, r2


def fisher_two_sided(a, n1, b, n2):
    assert 0 <= a <= n1 and 0 <= b <= n2
    successes = a + b
    min_a, max_a = max(0, successes - n2), min(n1, successes)
    den = math.comb(n1 + n2, successes)
    def mass(k):
        return math.comb(n1, k) * math.comb(n2, successes - k)
    obs = mass(a)
    return sum(mass(k) for k in range(min_a, max_a + 1)
               if mass(k) <= obs) / den


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--publisher-2020", required=True, type=pathlib.Path)
    p.add_argument("--dryad-xlsx", required=True, type=pathlib.Path)
    p.add_argument("--publisher-2018", required=True, type=pathlib.Path)
    args = p.parse_args()
    original_bytes(args.publisher_2020, SHA_2020_PDF, b"%PDF")
    original_bytes(args.publisher_2018, SHA_2018_PDF, b"%PDF")
    raw = original_bytes(args.dryad_xlsx, SHA_2020_XLSX, b"PK")
    pdf2020_p2 = original_pdf_text(args.publisher_2020, 2, layout=False)
    pdf2020_p3 = original_pdf_text(args.publisher_2020, 3, layout=False)
    pdf2018_p5 = original_pdf_text(args.publisher_2018, 5, layout=False)
    for needle in ("species richness", "excluding bare sediment",
                   "0.171", "0.633", "0.238", "0.825"):
        assert needle in pdf2020_p2, ("2020_TABLE1_LOCALE_FAIL", needle)
    for needle in ("38 out of 42", "5 out of 6", "0.503",
                   "53.5%", "27.5%", "42.7%", "18.9%"):
        assert needle in pdf2020_p3, ("2020_RESULTS_LOCALE_FAIL", needle)
    for needle in ("only 5 out of 66", "4 out of 6", "0.002"):
        assert needle in pdf2018_p5, ("2018_RESULTS_LOCALE_FAIL", needle)
    print("THREE_EXACT_ORIGINAL_SOURCE_SHA_PASS: 2018/2020 publisher PDFs + 2020 Dryad original XLSX")
    print("PAGE_ANCHORS_PASS: 2020 PDF p2 Table1, p3 Results, 2018 PDF p5 Results")
    records = read_original_workbook(raw)
    assert len(records) == 48, "EXPECTED_48_TANK_RECORDS"
    assert set(row["Treatment"] for row in records) == set(TREATMENT_RICHNESS)
    expected = [(float(block), treatment) for block in range(1, 7)
                for treatment in TREATMENT_RICHNESS]
    observed = [(r["Block "], r["Treatment"]) for r in records]
    assert len(set(observed)) == 48 and set(observed) == set(expected), "BLOCK_TREATMENT_BALANCE_FAIL"
    assert collections.Counter(r["Sprichness"] for r in records) == {
        0.0: 6, 1.0: 18, 2.0: 18, 3.0: 6
    }, "RICHNESS_DESIGN_FAIL"
    numeric = ["InvRoot", "InvShoot", "InvRoot_Shoot", "InvRGR",
               "InvBiomass", "NatBiomass"]
    for row in records:
        assert row["Sprichness"] == float(TREATMENT_RICHNESS[row["Treatment"]])
        assert all(isinstance(row[c], (float, int)) and
                   math.isfinite(row[c]) for c in numeric), ("NON_NUMERIC_RESPONSE", row)
        assert all(row[c] >= 0 for c in numeric)
        assert abs(row["InvRoot"] + row["InvShoot"] - row["InvBiomass"]) < 1e-10
        assert row["InvShoot"] > 0
        assert abs(row["InvRoot"] / row["InvShoot"] - row["InvRoot_Shoot"]) < 1e-10
    print("DRYAD_DESIGN_PASS: 48 unique tanks, 8 distinct combinations x 6 blocks, source species richness 0/1/2/3 = 6/18/18/6")
    print("DRYAD_IDENTITY_PASS: 48/48 root+shoot=total, root/shoot ratio exact")
    bare = [r for r in records if r["Treatment"] == "Bare"]
    planted = [r for r in records if r["Treatment"] != "Bare"]
    assert len(bare) == 6 and len(planted) == 42
    expected_reductions = {
        "InvRoot": 53.5, "InvShoot": 27.5,
        "InvRoot_Shoot": 42.7, "InvRGR": 18.9,
    }
    for key, source_rounded in expected_reductions.items():
        untreated = statistics.mean(r[key] for r in bare)
        treated = statistics.mean(r[key] for r in planted)
        reduction = 100 * (1 - treated / untreated)
        assert abs(reduction - source_rounded) < 0.051, ("PUBLISHED_REDUCTION_MISMATCH", key)
        print(f"R10_GROWTH_REDUCTION {key}: bare_mean={untreated:.7f}, "
              f"planted_mean={treated:.7f}, source_reduction_reproduced={reduction:.3f}%")
    model = ols_simple([r["NatBiomass"] for r in records],
                       [r["InvBiomass"] for r in records])
    slope, intercept, t, r2 = model
    assert abs(slope - (-0.03)) < 0.005 and abs(intercept - 0.24) < 0.005
    assert abs(t - (-4.38)) < 0.02
    print(f"R10_FIGURE2_SIMPLE_OLS_REPRODUCED: y={slope:.7f}*native_biomass+{intercept:.7f}, "
          f"t={t:.5f}, R2={r2:.5f}, N=48 (source Figure2 rounds slope=-0.03/intercept=0.24/t=-4.38)")
    only_planted = ols_simple([r["NatBiomass"] for r in planted],
                              [r["InvBiomass"] for r in planted])
    print(f"DESCRIPTIVE_ONLY_PLANTED_NATIVE_BIOMASS_OLS: slope={only_planted[0]:.6f}, "
          f"t={only_planted[2]:.4f}, R2={only_planted[3]:.4f} (not authors' GLMM)")
    block_contrasts = []
    for block in range(1, 7):
        rows = [r for r in records if r["Block "] == float(block)]
        bare_value = next(r["InvBiomass"] for r in rows if r["Treatment"] == "Bare")
        planted_mean = statistics.mean(
            r["InvBiomass"] for r in rows if r["Treatment"] != "Bare"
        )
        block_contrasts.append(bare_value - planted_mean)
    print(f"BLOCK_BARE_MINUS_PLANTED_TOTAL_FINAL_BIOMASS: "
          f"{[round(v,6) for v in block_contrasts]} "
          f"positive_blocks={sum(v>0 for v in block_contrasts)}/6; no inferential claim")
    assert all(v > 0 for v in block_contrasts)
    for richer in (0, 1, 2, 3):
        grp = [r for r in records if r["Sprichness"] == float(richer)]
        print(f"BY_RICHNESS_LEVEL {richer}: n={len(grp)}, "
              f"mean_invader_total={statistics.mean(r['InvBiomass'] for r in grp):.6f}, "
              f"mean_native_total={statistics.mean(r['NatBiomass'] for r in grp):.6f}")
    # Original published attached-colonization counts; not columns of Dryad workbook.
    p18 = fisher_two_sided(4, 6, 5, 66)
    p20 = fisher_two_sided(5, 6, 38, 42)
    assert abs(p18 - 0.0016263554530219835) < 1e-12
    # Source rounded p20=.503.
    assert abs(p20 - 0.503) < 0.002
    d18 = 5/66 - 4/6
    d20 = 38/42 - 5/6
    print(f"PUBLISHED_BINARY_OUTCOMES_ONLY: 2018 bare4/6, planted5/66, "
          f"Fisher_two_sided={p18:.8f}, planted_minus_bare={d18:.6f}")
    print(f"PUBLISHED_BINARY_OUTCOMES_ONLY: 2020 bare5/6, planted38/42, "
          f"Fisher_two_sided={p20:.8f}, planted_minus_bare={d20:.6f}")
    print(f"CROSS_STUDY_DESCRIPTIVE_RISK_DIFFERENCE_GAP={d20-d18:.6f}; "
          "different invader, geography, treatments and independent years; NOT causal site-by-study interaction")
    print("CRITICAL_SOURCE_LIMIT: 2020 original Dryad workbook contains final biomass "
          "but NO per-tank binary attached-colonization indicator. Source Table1 "
          "within-planted GLMM p=[0.171,0.633,0.238,0.825] NOT refitted.")
    print("R10_CROSS_STUDY_RAW_SOURCE_AUDIT_PASS")


if __name__ == "__main__":
    main()
