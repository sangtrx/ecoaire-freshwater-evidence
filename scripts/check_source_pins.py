"""Check PDF identities and page locations with Poppler's pdftotext."""

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "lennon2003": "Lennon_2003_Oikos.pdf",
    "dzialowski2007": "Dzialowski_2007_BiologicalInvasions.pdf",
    "petruzzella2018": "Petruzzella_2018_Frontiers.pdf",
}


def normalize(text):
    return " ".join(text.lower().split())


def checked_pages(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Checksum mismatch for {path.name}")
    text = subprocess.check_output(["pdftotext", "-layout", str(path), "-"], encoding="utf-8")
    return {i: normalize(page) for i, page in enumerate(text.split("\f"), start=1)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf-dir", required=True, type=Path)
    parser.add_argument("--supplementary-pdf", type=Path)
    args = parser.parse_args()
    data = json.loads((ROOT / "data/evidence.json").read_text(encoding="utf-8"))
    provenance = data["provenance"]
    total = 0
    for study in data["studies"]:
        key = study["id"]
        pages = checked_pages(args.pdf_dir / FILES[key], provenance["author_fulltext_pdf_sha256"][key])
        for pin in study["pins"]:
            needle = normalize(pin["needle"])
            matches = [page for page, text in pages.items() if needle and needle in text]
            if matches != [pin["page"]]:
                raise ValueError(f"{pin['id']} expected PDF page {pin['page']}, matched {matches}")
            print(f"{pin['id']}  {key}  PDF page {pin['page']}")
            total += 1
    print(f"Checked {total} source locations. Read chart values directly from the figures.")

    if args.supplementary_pdf:
        supplement = provenance["petruzzella_supplementary_original"]
        pages = checked_pages(args.supplementary_pdf, supplement["sha256"])
        for figure in range(1, 6):
            if f"supplementary figure {figure}" not in pages.get(figure + 1, ""):
                raise ValueError(f"Missing supplementary figure {figure}")
        print("Checked all five supplementary captions.")


if __name__ == "__main__":
    main()
