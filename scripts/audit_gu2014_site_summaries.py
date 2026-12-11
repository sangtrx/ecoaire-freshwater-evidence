#!/usr/bin/env python3
"""A bounded reproducibility diagnostic, NOT replication of Gu's site-level fit."""
import csv, math, pathlib
path=pathlib.Path(__file__).resolve().parents[1]/"data/gu2014_published_site_aggregates.csv"
rows=list(csv.DictReader(path.open(newline="",encoding="utf-8")))
assert len(rows)==5
x=[float(r["species_richness"]) for r in rows]
ratio=[float(r["mean_tilapia_catch_kg"])/float(r["mean_total_catch_kg"]) for r in rows]
y=[math.log(v) for v in ratio]
xm=sum(x)/len(x);ym=sum(y)/len(y)
sxy=sum((a-xm)*(b-ym) for a,b in zip(x,y))
sxx=sum((a-xm)**2 for a in x)
syy=sum((b-ym)**2 for b in y)
slope=sxy/sxx
r2=sxy**2/(sxx*syy)
for row,v in zip(rows,ratio):
 print(f'{row["site"]:10s} richness={row["species_richness"]:>2s} ratio_of_reported_means={v:.5f}')
print(f'RATIO-OF-MEANS LOG REGRESSION: n={len(x)}, slope={slope:+.6f}, R_squared={r2:.6f}')
print('SOURCE REPORT: Figure 3 says NEGATIVE direction with R_squared=0.988; raw survey-level ratios unavailable for independent reproduction.')
print('IMPORTANT: ratio(mean catches) need NOT equal mean(catch ratios), so this diagnostic cannot prove a publication error.')
assert slope>0 and 0.799<r2<0.802
