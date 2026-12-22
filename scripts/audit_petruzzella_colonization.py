#!/usr/bin/env python3
"""Sensitivity audit of PUBLISHED summary counts, not a new ecological experiment.

Source: Petruzzella et al. (2018) Table 1 and sediment-attachment Results (printed p.5).
The FIGURE 1A root-presence/formation mixed model is a DIFFERENT outcome
and MUST NOT be compared as if it modeled attached-colonization counts.
12 assemblages each have six distinct greenhouse mesocosms; success is a
mesocosm with at least one attached invader fragment, not 2 independent shoots.
The per-treatment allocation is partly reconstructed using reported
percentages and the total five successes among 66 native-planted mesocosms.

The simple exact tests do NOT reproduce the source's blocked GLMMs and do
NOT identify an independent causal richness effect.
"""
import argparse,collections,csv,hashlib,math,pathlib,subprocess

parser=argparse.ArgumentParser()
parser.add_argument("--original-pdf",type=pathlib.Path,
                    help="Original 2018 publisher PDF; SHA and original source text verification")
args=parser.parse_args()
if args.original_pdf:
  expected="040d0b6e491dc700a1f53ee16345f00ab85f6be80d1f3956907c5024397cfd87"
  raw=args.original_pdf.read_bytes()
  assert raw.startswith(b"%PDF") and hashlib.sha256(raw).hexdigest()==expected, "PETRUZZELLA_ORIGINAL_SOURCE_SHA_FAIL"
  def pdf_text(page):
    q=subprocess.run(["pdftotext","-layout" if page==3 else "-raw","-f",str(page),"-l",str(page),
                       str(args.original_pdf),"-"],capture_output=True,text=True,
                      check=True,timeout=15)
    return " ".join(q.stdout.lower().split())
  table=pdf_text(3);results=pdf_text(5)
  for needle in ["table 1", "m+p+c+u", "72 mesocosms"]:
    assert needle in table,("SOURCE_DESIGN_MISSING",needle)
  for needle in ["only 5 out of 66", "4 out of 6", "u. vulgaris", "16.7%", "0.002"]:
    assert needle in results,("SOURCE_RESULTS_MISSING",needle)
  print("PUBLISHED_PDF_SHA_AND_DESIGN_RESULTS_PASS: Table 1 p3, Results p5 verified")
root=pathlib.Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((root/"data/petruzzella2018_treatments.csv").open(newline="",encoding="utf-8")))
assert len(rows)==12
assert [int(r["treatment"]) for r in rows]==list(range(1,13))
assert len(set(r["assemblage"] for r in rows))==12
# Table 1 gives six tanks per assemblage. Read p. 5's 16.7% as applying
# separately to PU and CU for this CSV. Pooling both allows two more splits.
by_name={r["assemblage"]:r for r in rows}
for pair in ("C+U","P+U"):
  assert by_name[pair]["source_basis"].startswith("assumed_one_each_")
assert by_name["M+P+C+U"]["source_basis"].startswith("inferred_zero_by_subtraction")
for pu,cu in ((2,0),(1,1),(0,2)):
  assert round(100*(pu+cu)/12,1)==16.7 and 5-3-pu-cu==0
print("PU_CU_SPLIT: CSV assumes 1+1. Pooled 16.7% also allows 2+0 or 0+2. All give two pair successes and zero other planted successes outside U, PU and CU.")
expected_nonzero={"bare":4,"U":3,"C+U":1,"P+U":1}
for r in rows:
  assert int(r["sediment_attached_root_colonized"])==expected_nonzero.get(r["assemblage"],0),("TREATMENT_COUNT_SOURCE_MISMATCH",r["assemblage"])
denom=collections.Counter()
success=collections.Counter()
for r in rows:
 n=int(r["replicates"]);k=int(r["sediment_attached_root_colonized"]);z=int(r["richness"])
 assert n==6 and 0<=k<=n
 assert z== (0 if r["assemblage"]=="bare" else len(r["assemblage"].split("+")))
 denom[z]+=n;success[z]+=k
assert dict(denom)=={0:6,1:24,2:36,4:6}
assert dict(success)=={0:4,1:3,2:2,4:0}
assert sum(success.values())==9 and sum(denom.values())==72
assert sum(success[r] for r in [1,2,4])==5

# Original Table 1 has 1/4/6/1 distinct compositions at richness 0/1/2/4,
# NOT a balanced independent 4-richness x 3-function factorial. One unique
# four-species composition is replicated six times (six mesocosms).
rich_treatments=collections.Counter(int(x["richness"]) for x in rows)
assert dict(rich_treatments)=={0:1,1:4,2:6,4:1}
def summarize_subgroup(predicate):
  group=[x for x in rows if predicate(x)]
  return (sum(int(x["sediment_attached_root_colonized"]) for x in group),
          sum(int(x["replicates"]) for x in group))
def includes(x,short):
  return short in x["assemblage"].split("+")
uplus=summarize_subgroup(lambda x: includes(x,"U"))
uminus=summarize_subgroup(lambda x: x["assemblage"]!="bare" and not includes(x,"U"))
rooted=summarize_subgroup(lambda x: x["assemblage"]!="bare" and
                          (includes(x,"M") or includes(x,"P")))
notrooted=summarize_subgroup(lambda x: x["assemblage"]!="bare" and
                             not includes(x,"M") and not includes(x,"P"))
assert uplus==(5,30) and uminus==(0,36)
assert rooted==(1,48) and notrooted==(4,18)


def fisher_two_sided(a,b,c,d):
  """Enumerate hypergeometric allocations conditional on margins."""
  n1=a+b;n2=c+d;pos=a+c;N=n1+n2
  lo=max(0,pos-n2);hi=min(n1,pos)
  total=math.comb(N,pos)
  ways=lambda x: math.comb(n1,x)*math.comb(n2,pos-x)
  obs=ways(a)
  return sum(ways(x) for x in range(lo,hi+1) if ways(x)<=obs)/total

def wilson(k,n,z=1.959963984540054):
  p=k/n;c=(p+z*z/(2*n))/(1+z*z/n)
  h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
  return c-h,c+h


def newcombe_difference(a,n1,b,n2):
  p1,p2=a/n1,b/n2
  l1,u1=wilson(a,n1)
  l2,u2=wilson(b,n2)
  return (p1-p2-math.sqrt((p1-l1)**2+(u2-p2)**2),
          p1-p2+math.sqrt((u1-p1)**2+(p2-l2)**2))
u_fisher=fisher_two_sided(uplus[0],uplus[1]-uplus[0],uminus[0],uminus[1]-uminus[0])
root_fisher=fisher_two_sided(rooted[0],rooted[1]-rooted[0],
                             notrooted[0],notrooted[1]-notrooted[0])
presence_rd95=newcombe_difference(4,6,5,66)
assert abs(u_fisher-0.01594574780058651)<1e-12
assert abs(root_fisher-0.01739389642615449)<1e-12
assert abs(presence_rd95[0]-0.21343900228781104)<1e-12
assert abs(presence_rd95[1]-0.8313411613995887)<1e-12

main=fisher_two_sided(4,2,5,61)
within=fisher_two_sided(3,21,2,40)
assert abs(main-0.0016263554530219835)<1e-12
assert abs(within-0.3448755545529739)<1e-12

def planted_score_one_sided():
  # Post-hoc conditional randomization diagnostic; ignores blocks and identity.
  total=math.comb(66,5)
  obs=3*1+2*2+0*4
  count=0
  for a in range(6):
   for b in range(6-a):
    c=5-a-b
    if a>24 or b>36 or c>6:continue
    if a+2*b+4*c<=obs:
      count+=math.comb(24,a)*math.comb(36,b)*math.comb(6,c)
  return count/total
trend=planted_score_one_sided()
assert abs(trend-0.1902398676592225)<1e-12

print("PETRUZZELLA PUBLISHED-SUMMARY AUDIT (not raw-data replication)")
for rich in [0,1,2,4]:
 a,b=wilson(success[rich],denom[rich])
 print(f"Richness {rich}: {success[rich]}/{denom[rich]} ({success[rich]/denom[rich]:.3f}), Wilson 95% [{a:.3f}, {b:.3f}]")
print(f"Bare vs any native planting: 4/6 vs 5/66; risk difference +{100*(4/6-5/66):.1f} percentage points; 2-sided Fisher p={main:.6f}")
print(f"R9_BARE_NATIVE_NEWCOMBE95: RD=+{4/6-5/66:.6f}, 95% CI=[{presence_rd95[0]:.6f},{presence_rd95[1]:.6f}]")
print(f"R9_U_ASSOCIATION: U present {uplus[0]}/{uplus[1]} vs U absent {uminus[0]}/{uminus[1]}; Fisher two-sided={u_fisher:.8f} (exploratory, multiple comparisons, not causality)")
print(f"R9_ROOTED_ASSOCIATION (assumes PU=CU=1, allocation sensitive): rooted-native present {rooted[0]}/{rooted[1]} vs absent {notrooted[0]}/{notrooted[1]}; Fisher two-sided={root_fisher:.8f} (exploratory)")
print(f"R9_FOUR_SPECIES_UNCERTAINTY: one assemblage 0/6, Wilson upper95={wilson(0,6)[1]:.6f}; not universal protection")
print("R9_TREATMENT_STRUCTURE_PASS: 12 compositions 0/1/2/4 -> 1/4/6/1 unique assemblages; no richness-3 treatment")
print("R9_CONSTRUCT_GUARD: exactly 5/5 planted successes occur with Utricularia vulgaris, not all five necessarily 'root formation' events")

print(f"Within native planted 1 vs 2–4 species: 3/24 vs 2/42; 2-sided Fisher p={within:.6f}")
print(f"Within native planted, exact conditional richness score one-sided p={trend:.6f} (illustrative, assumes exchangeable tanks)")
print("WARN: 4-species treatment contains only ONE unique assemblage and six tanks, despite 4 richness levels × 3 functional-group descriptions.")
print("WARN: sediment-ATTACHED colonization means >=1 invader fragment rooted IN SUBSTRATE per MESOCOSM, not simply root presence in Fig.1A, nor independent fragments.")
print("WARN: Fig.1A root-presence mixed model (p=0.002) is a DISTINCT outcome; these attached-colonization diagnostics do not retest it.")
print("SENSITIVITY_AUDIT_PASS: source counts internally consistent, exact calculations reproduced.")
