#!/usr/bin/env python3
"""Inspect the original Hi-Knowledge BR workbook (stdlib only; no edits).

The actual file's core.xml is a provenance clue, not a guarantee about
complete bibliographic coverage. Supply original workbook downloaded at:
https://v2020.hi-knowledge.org/invasion-biology/excel/Hi-K_Biotic_resistance.xlsx
"""
import argparse,collections,hashlib,pathlib,xml.etree.ElementTree as ET,zipfile

p=argparse.ArgumentParser()
p.add_argument("--xlsx",type=pathlib.Path,required=True)
args=p.parse_args()
raw=args.xlsx.read_bytes()
digest=hashlib.sha256(raw).hexdigest()
expected="f5ed24711d66c39c70a0e53371c33ab72ffd0eb2c50701d7ba2ebbc577147e77"
assert digest==expected,f"SHA mismatch: expected original {expected}; actual {digest}"
ns={"x":"http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "dc":"http://purl.org/dc/terms/"}
with zipfile.ZipFile(args.xlsx) as z:
 core=ET.fromstring(z.read("docProps/core.xml"))
 modified=core.find("dc:modified",ns).text
 root=ET.fromstring(z.read("xl/sharedStrings.xml"))
 shared=["".join(t.text or "" for t in si.iter("{"+ns["x"]+"}t")) for si in root.findall("x:si",ns)]
 sheet=ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
 years=collections.Counter()
 rows={}
 candidates=0
 for row in sheet.findall(".//x:sheetData/x:row",ns):
  rid=int(row.get("r"))
  if rid<4:continue
  data={}
  for cell in row.findall("x:c",ns):
   val=cell.find("x:v",ns)
   if val is None:continue
   v=val.text or ""
   if cell.get("t")=="s":v=shared[int(v)]
   data[cell.get("r").rstrip("0123456789")]=v
  if data.get("A"):candidates+=1
  if data.get("B","").isdigit() and 1800<int(data["B"])<2100:years[int(data["B"])]+=1
  if rid in [56,71,94,117,144,158]:rows[rid]={key:data.get(key) for key in ("A","B","C","E","AF")}
assert modified=="2017-10-17T10:22:25Z",modified
assert max(years)==2015,max(years)
assert "Petruzzella" not in " ".join((r.get("A") or "") for r in rows.values())
assert rows[56]["E"]=="Supported" and rows[94]["E"]=="Questioned"
assert rows[71]["E"]=="Supported" and rows[144]["E"]=="Undecided"
assert rows[117]["B"]=="2013" and rows[117]["E"]=="Supported"
assert "michelan" in (rows[117]["A"] or "").lower() and "native macrophyte density" in (rows[117]["C"] or "").lower()
assert rows[117]["AF"]=="Terrestrial","Preserve historical workbook's original habitat coding"
print("HIK_ROW_117_METADATA_BOUNDARY: Michelan et al. 2013 expert Supported, AF=Terrestrial in original sheet; original published aquatic greenhouse PDF is a freshwater study. Do not silently recode expert values.")

print("ORIGINAL_BR_WORKBOOK_SHA256",digest)
print("FILE_CORE_METADATA_MODIFIED_UTC",modified)
print("LATEST_ARTICLE_YEAR_OBSERVED",max(years),"publication_count",candidates)
for n,r in rows.items():
 print("HIK_ROW",n,"year",r["B"],"label",r["E"],"title",r["C"])
print("WORKBOOK_PROVENANCE_PASS: Historical snapshot supports no coding claim for 2018 (does not establish data completeness).")
