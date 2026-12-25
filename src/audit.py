"""
Dose audit: how many dose items (from dose_truth.py) survive text extraction
exactly as printed?

Compares up to 3 versions of each leaflet:
  raw      = plain pdftotext (what most RAG demos use)
  fixed    = Bangla OCR (chili) or SutonnyMJ->Unicode converter (tomato)
  verified = fixed text after manual correction (if it exists)

Run:  python src/audit.py
"""
import re
import subprocess
import unicodedata
from pathlib import Path

import pandas as pd
from dose_truth import TRUTH

FIXED = {"chili_fruit_borer": "chili_fruit_borer_ocr.txt",
         "chili_anthracnose": "chili_anthracnose_ocr.txt",
         "chili_mite": "chili_mite_ocr.txt",
         "tomato_fruit_borer": "tomato_fruit_borer_bijoy.txt",
         "tomato_anthracnose": "tomato_anthracnose_bijoy.txt"}


def norm(text):
    # NFD so that য় / ড় typed two ways compare equal; drop ZWJ/ZWNJ;
    # join line breaks so an item split across two lines still matches
    text = unicodedata.normalize("NFD", text)
    text = text.replace("\u200c", "").replace("\u200d", "")
    return re.sub(r"\s+", " ", text)


def versions(doc):
    raw = subprocess.run(["pdftotext", f"data/raw/{doc}.pdf", "-"],
                         capture_output=True, text=True).stdout
    out = {"raw": raw,
           "fixed": Path(f"data/extracted/{FIXED[doc]}").read_text()}
    ver = Path(f"data/verified/{doc}.txt")
    if ver.exists():
        out["verified"] = ver.read_text()
    return out


def main():
    rows = []
    for doc, items in TRUTH.items():
        for name, text in versions(doc).items():
            t = norm(text)
            for kind, item in items:
                rows.append({"doc": doc, "version": name, "kind": kind,
                             "item": item, "found": norm(item) in t})
    df = pd.DataFrame(rows)
    df.to_csv("results/dose_audit.csv", index=False)

    print("Dose items found exactly (%), by document")
    print((df.pivot_table(index="doc", columns="version", values="found",
                          aggfunc="mean") * 100).round(0).to_string())
    print("\nBy kind (all 5 documents)")
    print((df.pivot_table(index="kind", columns="version", values="found",
                          aggfunc="mean") * 100).round(0).to_string())
    n = df[df.version == "raw"].shape[0]
    print(f"\nTotal dose items: {n}")
    print(df.groupby("version")["found"].agg(["sum", "count"]).to_string())
    print("\nMissed in the fixed version:")
    miss = df[(df.version == "fixed") & ~df.found]
    print(miss[["doc", "kind", "item"]].to_string(index=False))


if __name__ == "__main__":
    main()
