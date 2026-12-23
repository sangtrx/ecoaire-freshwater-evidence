"""Recalculate the three two-sided Fisher tests described in the study notes."""

import csv
import json
from collections import Counter
from math import comb, isclose
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def fisher(first, second):
    """Sum probabilities no greater than the observed table's, at fixed margins."""
    a, n = first
    b, m = second
    if not (0 <= a <= n and 0 <= b <= m and n > 0 and m > 0):
        raise ValueError("Expected counts between zero and the group size")
    total = a + b

    def weight(k):
        return comb(n, k) * comb(m, total - k)

    observed = weight(a)
    possible = range(max(0, total - m), min(n, total) + 1)
    return sum(w for w in map(weight, possible) if w <= observed) / comb(n + m, total)


def plant_groups():
    """Aggregate tanks by native richness, keeping the bare tanks separate."""
    with (DATA / "petruzzella2018_treatments.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    # Table 1 gives the composition and six replicate tanks for each treatment.
    names = ["bare", "M", "P", "C", "U", "M+P", "C+U", "M+C", "M+U", "P+C", "P+U", "M+P+C+U"]
    assert [r["assemblage"] for r in rows] == names
    tanks, events = Counter(), Counter()
    counts = {"bare": 4, "U": 3, "P+U": 1, "C+U": 1}
    pair_events = pair_tanks = 0
    for index, row in enumerate(rows, 1):
        name = row["assemblage"]
        richness = int(row["richness"])
        n = int(row["replicates"])
        k = int(row["sediment_attached_root_colonized"])
        assert int(row["treatment"]) == index and n == 6
        assert richness == (0 if name == "bare" else len(name.split("+")))
        assert k == counts.get(name, 0), f"Unexpected attachment count for {name}"
        if name in ("P+U", "C+U"):
            pair = name.replace("+", "")
            assert row["source_basis"] == f"assumed_one_each_{pair}_p5_16point7pct_pair_rate"
            pair_events += k
            pair_tanks += n
        elif name == "M+U":
            assert row["source_basis"] == "Results_p5_MU_zero"
        elif name == "M+P+C+U":
            assert row["source_basis"].startswith("inferred_zero_by_subtraction")
        tanks[richness] += n
        events[richness] += k

    assert dict(tanks) == {0: 6, 1: 24, 2: 36, 4: 6}
    assert dict(events) == {0: 4, 1: 3, 2: 2, 4: 0}
    # Reading 16.7% as a pooled rate also permits 2–0 or 0–2 across PU and CU.
    # Both pairs have richness two, so the total for that level stays fixed.
    assert (pair_events, pair_tanks) == (2, 12)
    assert round(100 * pair_events / pair_tanks, 1) == 16.7

    def group(*levels):
        return sum(events[i] for i in levels), sum(tanks[i] for i in levels)

    return group(0), group(1, 2, 4), group(1), group(2, 4)


def compare(label, a, b, expected):
    p = fisher(a, b)
    assert isclose(p, expected, abs_tol=1e-12, rel_tol=0)
    print(f"{label}  {a[0]}/{a[1]} vs {b[0]}/{b[1]}  Fisher p = {p:.8f}")


def main():
    data = json.loads((DATA / "evidence.json").read_text(encoding="utf-8"))
    studies = {s["id"]: s for s in data["studies"]}
    # The authors used three food webs. Only this exploratory comparison pools two.
    rows = studies["dzialowski2007"]["result"]["rows"]
    depleted, restocked, predators = [tuple(r[1:]) for r in rows]
    assert (depleted, restocked, predators) == ((4, 8), (0, 8), (0, 8))
    pooled = (restocked[0] + predators[0], restocked[1] + predators[1])
    compare("Exploratory food-web comparison", depleted, pooled, 70 / 10626)

    bare, planted, mono, multi = plant_groups()
    rows = studies["petruzzella2018"]["result"]["rows"]
    assert [tuple(r[1:]) for r in rows] == [bare, planted]
    compare("Sediment attachment", bare, planted, 0.0016263554530219835)
    compare("Exploratory planted-only comparison, ignoring blocks", mono, multi, 0.3448755545529739)


if __name__ == "__main__":
    main()
