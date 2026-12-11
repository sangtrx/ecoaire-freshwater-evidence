#!/usr/bin/env python3
"""Stdlib-only reproducibility and semantic guardrails for the original-paper matrix."""
import json, pathlib, re, csv
root=pathlib.Path(__file__).resolve().parents[1]
d=json.loads((root/'data/evidence.json').read_text())
assert d['hypothesis']['id']=='BR'
assert len(d['studies'])==3 and {s['id'] for s in d['studies']}=={'lennon2003','dzialowski2007','gu2014'}
assert {s['expert']['row'] for s in d['studies']}=={56,71,94}
assert all(s['doi'].startswith('10.') and s['pdf'].startswith('https://') for s in d['studies'])
for s in d['studies']:
 for facet in 'HOCE':
  assert s[facet].strip(), (s['id'],facet)
  assert any(x['facet']==facet for x in s['pins']), (s['id'],'unpinned',facet)
 for p in s['pins']:
  assert p['id'].strip() and p['page']>=1 and p['printed'] and p['section'] and p['locator']
 assert all('richness' in s['H'].lower()+s['O'].lower()+s['C'].lower()+s['E'].lower() for _ in [0]), s['id']
assert 'including nile tilapia' in next(x for x in d['studies'] if x['id']=='gu2014')['O'].lower()
assert 'not independently randomized' in next(x for x in d['studies'] if x['id']=='lennon2003')['C']
assert 'biomass and richness jointly changed' in next(x for x in d['studies'] if x['id']=='dzialowski2007')['E']
rows=list(csv.DictReader((root/'data/hi_knowledge_annotations.csv').open()))
assert len(rows)==3
assert {int(r['excel_row']) for r in rows}=={56,71,94}
methods=(root/'docs/METHODOLOGY.md').read_text()
assert len(re.findall(r'\b[\w-]+\b', methods))<650, 'Methodology longer than one-page budget'
README=(root/'README.md').read_text()
assert 'AI-assisted tools disclosure' in README and 'ChatGPT' in README
assert 'no independent reviewer has run' in (root/'docs/RESEARCH.md').read_text().lower()
print('DATA_SCHEMA_PASS: 3 papers x 4 facets, DOI/source pins, expert rows, no unqualified causality; one-page methodology',len(re.findall(r'\b[\w-]+\b',methods)),'words')
