#!/usr/bin/env python3
"""Audited 2x2 sensitivity for Dzialowski et al. (2007) published food-web result.

This deliberately collapses AZ+IP and nutrient strata to show transparent
uncertainty / possible reclassification sensitivity. It is NOT the original
authors' multi-factor G^2 model, nor a randomized intervention on richness alone.

No third-party dependencies or unpublished tank-level data are required.
"""
import argparse
import hashlib
import math
import pathlib
import subprocess

SOURCE_SHA256 = "232d7d78d118cca3de7a990d1e80f3d0411b76e4f6aabc1712feea3c4eb34360"


def fisher_two_sided(a, n1, c, n0):
    assert 0 <= a <= n1 and 0 <= c <= n0 and n1 > 0 and n0 > 0
    total = a + c
    denominator = math.comb(n1+n0, total)
    low, high = max(0, total-n0), min(n1, total)
    def prob(k):
        return math.comb(n1,k)*math.comb(n0,total-k)/denominator
    observed = prob(a)
    return sum(prob(k) for k in range(low,high+1)
               if prob(k) <= observed + 1e-12)


def wilson(k, n, z=1.959963984540054):
    assert 0 <= k <= n
    p = k/n
    denominator = 1 + z*z/n
    center = (p + z*z/(2*n))/denominator
    radius = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/denominator
    return (max(0.0,center-radius), min(1.0,center+radius))


def newcombe_difference(a, n1, c, n0):
    """Newcombe 1998 method 10 without continuity correction, two independent proportions."""
    p1,p0=a/n1,c/n0
    l1,u1=wilson(a,n1)
    l0,u0=wilson(c,n0)
    return (
        (p1-p0)-math.sqrt((p1-l1)**2+(u0-p0)**2),
        (p1-p0)+math.sqrt((u1-p1)**2+(p0-l0)**2),
    )


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--original-pdf",required=True,type=pathlib.Path)
    args=parser.parse_args()
    raw=args.original_pdf.read_bytes()
    assert raw.startswith(b"%PDF") and hashlib.sha256(raw).hexdigest()==SOURCE_SHA256, "ORIGINAL_SOURCE_SHA_FAIL"
    result=subprocess.run(["pdftotext","-layout",str(args.original_pdf),"-"],
                          check=True,capture_output=True,text=True,timeout=20)
    txt=" ".join(result.stdout.split()).lower()
    for needle in ["four of the eight", "did not establish in any mesocosms",
                   "16 mesocosms", "g2 = 10.52", "p = 0.005",
                   "density greater than", "0.05 l", "difficult to conclude"]:
        assert needle in txt,("SOURCE_LOCALE_FAIL",needle)
    print("ORIGINAL_PDF_SHA_PASS; SOURCE_LOCALE_PASS: main published claims visibly present as PDF text")
    a,n1,c,n0=4,8,0,16
    exact=fisher_two_sided(a,n1,c,n0)
    l,u=newcombe_difference(a,n1,c,n0)
    print(f"PUBLISHED_COUNT_COLLAPSE: LZ {a}/{n1} established, AZ+IP {c}/{n0}; risk_difference={a/n1-c/n0:.6f}")
    print(f"EXPLORATORY_FISHER_2SIDED={exact:.8f}; NEWCOMBE_95PCT_RD_CI=[{l:.6f},{u:.6f}]")
    print("PUBLISHED_ORIGINAL: 3-food-web x 2-phosphorus G^2=10.52, P=0.005; our pooled Fisher is a DIFFERENT analysis")
    assert abs(exact-70/10626)<1e-12
    assert l>0 and u<1
    print("SINGLE_OR_DOUBLE_ENDPOINT_STATUS_SENSITIVITY (hypothetical misclassifications, not observed):")
    for x1,x0 in [(4,0),(3,0),(4,1),(3,1),(2,0),(4,2)]:
        p=fisher_two_sided(x1,n1,x0,n0)
        print(f"  LZ={x1}/8 vs AZ+IP={x0}/16: RD={x1/8-x0/16:.4f}; Fisher_two_sided={p:.7f}")
    assert fisher_two_sided(3,8,1,16)>0.05
    assert fisher_two_sided(3,8,0,16)<0.05
    assert fisher_two_sided(4,8,1,16)<0.05
    print("SCIENTIFIC_LIMITS: 24 mesocosms (not measured Daphnia individuals) are units; AZ+IP pooling ignores predator and phosphorus strata; intervention jointly alters native richness and biomass; interval uses independent-binomial approximation, separate from the published multifactor contingency test.")
    print("D2007_SUMMARY_SENSITIVITY_PASS")


if __name__=="__main__":
    main()
