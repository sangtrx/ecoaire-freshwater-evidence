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
import collections,csv,math,pathlib

root=pathlib.Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((root/"data/petruzzella2018_treatments.csv").open(newline="",encoding="utf-8")))
assert len(rows)==12
assert [int(r["treatment"]) for r in rows]==list(range(1,13))
assert len(set(r["assemblage"] for r in rows))==12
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
print(f"Within native planted 1 vs 2–4 species: 3/24 vs 2/42; 2-sided Fisher p={within:.6f}")
print(f"Within native planted, exact conditional richness score one-sided p={trend:.6f} (illustrative, assumes exchangeable tanks)")
print("WARN: 4-species treatment contains only ONE unique assemblage and six tanks, despite 4 richness levels × 3 functional-group descriptions.")
print("WARN: sediment-ATTACHED colonization means >=1 invader fragment rooted IN SUBSTRATE per MESOCOSM, not simply root presence in Fig.1A, nor independent fragments.")
print("WARN: Fig.1A root-presence mixed model (p=0.002) is a DISTINCT outcome; these attached-colonization diagnostics do not retest it.")
print("SENSITIVITY_AUDIT_PASS: source counts internally consistent, exact calculations reproduced.")
