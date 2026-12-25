"""
Step 1: get Bangla text out of the DAE PDF leaflets.

- Chili leaflets: their fonts give no usable text, so each page is rendered
  at 300 dpi and read with Tesseract OCR (Bengali + English models).
- Tomato leaflets: text is in the legacy SutonnyMJ (Bijoy) encoding, so it is
  converted to Unicode with bijoy2unicode.

Needs: poppler-utils (pdftoppm, pdftotext), tesseract with ben.traineddata
(set TESSDATA_PREFIX if it is not installed system-wide), bijoy2unicode.

Run:  python src/extract.py
"""
import subprocess
import tempfile
from pathlib import Path

from bijoy2unicode import converter

OCR_DOCS = ["chili_fruit_borer", "chili_anthracnose", "chili_mite"]
BIJOY_DOCS = ["tomato_fruit_borer", "tomato_anthracnose"]
OUT = Path("data/extracted")


def ocr(doc):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "300", "-png",
                        f"data/raw/{doc}.pdf", f"{tmp}/page"], check=True)
        texts = []
        for png in sorted(Path(tmp).glob("page*.png")):
            # --psm 4: treat the page as one column of lines of varied size
            r = subprocess.run(["tesseract", str(png), "-", "-l", "ben+eng",
                                "--psm", "4"], capture_output=True, text=True,
                               check=True)
            texts.append(r.stdout)
    return "\n".join(texts)


def bijoy(doc):
    raw = subprocess.run(["pdftotext", f"data/raw/{doc}.pdf", "-"],
                         capture_output=True, text=True, check=True).stdout
    return converter.Unicode().convertBijoyToUnicode(raw)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for doc in OCR_DOCS:
        (OUT / f"{doc}_ocr.txt").write_text(ocr(doc))
        print("OCR  ", doc)
    for doc in BIJOY_DOCS:
        (OUT / f"{doc}_bijoy.txt").write_text(bijoy(doc))
        print("Bijoy", doc)


if __name__ == "__main__":
    main()
