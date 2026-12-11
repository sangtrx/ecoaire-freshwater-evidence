#!/usr/bin/env python3
"""Check source pin page positions against downloaded original PDF text.

Requires poppler pdftotext and ORIGINAL PDFs downloaded separately by reader.
Does not bundle article PDFs or claim to validate ecological interpretation.
"""
import argparse,hashlib,json,pathlib,re,subprocess,sys
parser=argparse.ArgumentParser()
parser.add_argument("--pdf-dir",required=True,type=pathlib.Path)
args=parser.parse_args()
repo=pathlib.Path(__file__).resolve().parents[1]
data=json.loads((repo/"data/evidence.json").read_text())
files={"lennon2003":"Lennon_2003_Oikos.pdf","dzialowski2007":"Dzialowski_2007_BiologicalInvasions.pdf","petruzzella2018":"Petruzzella_2018_Frontiers.pdf"}
seen=0
for s in data["studies"]:
 p=args.pdf_dir/files[s["id"]]
 if not p.exists():
  print("SOURCE_MISSING",p,file=sys.stderr);sys.exit(2)
 checksum=hashlib.sha256(p.read_bytes()).hexdigest()
 wanted=data["provenance"]["author_fulltext_pdf_sha256"][s["id"]]
 if checksum!=wanted:raise RuntimeError(f'{p.name}: checksum differs from audited original PDF')
 for anchor in s["pins"]:
  assert anchor["needle"],anchor["id"]
  q=subprocess.run(["pdftotext","-f",str(anchor["page"]),"-l",str(anchor["page"]),"-layout",str(p),"-"],check=True,capture_output=True,text=True)
  norm=lambda t:" ".join(t.lower().split())
  if norm(anchor["needle"]) not in norm(q.stdout):
   print("PIN_FAIL",s["id"],anchor["id"],"PDF page",anchor["page"],"needle",anchor["needle"],file=sys.stderr)
   sys.exit(3)
  print("PIN_MATCH",s["id"],anchor["id"],"PDF page",anchor["page"])
  seen+=1
assert seen==sum(len(s["pins"]) for s in data["studies"])
print(f'SOURCE_PIN_PASS: {seen} anchors matched 3 audited source PDFs (checksum verified); science inference is NOT independently reviewed.')
