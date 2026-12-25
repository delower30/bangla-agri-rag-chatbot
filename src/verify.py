"""
Manual verification: fix OCR/converter errors that were checked against the
page image of each leaflet, and log every change.

Run:  python src/verify.py   (then python src/audit.py again)
"""
import re
import unicodedata
from pathlib import Path

import pandas as pd

SRC = {"chili_fruit_borer": "chili_fruit_borer_ocr.txt",
       "chili_anthracnose": "chili_anthracnose_ocr.txt",
       "chili_mite": "chili_mite_ocr.txt",
       "tomato_fruit_borer": "tomato_fruit_borer_bijoy.txt",
       "tomato_anthracnose": "tomato_anthracnose_bijoy.txt"}

# (document, wrong text, text on the page, what it is)
CORRECTIONS = [
    ("chili_fruit_borer", "সাইপারমেধিিন", "সাইপারমেথ্রিন", "product"),
    ("chili_fruit_borer", "ডেল্টামে্রিন", "ডেল্টামেথ্রিন", "product"),
    ("chili_fruit_borer", "সাইপারমেপ্জিনণপ্রপিনোফস", "সাইপারমেথ্রিন+প্রপিনোফস", "product"),
    ("chili_anthracnose", "(aS কেজি", "(প্রতি কেজি", "amount"),
    ("chili_anthracnose", "COA করতে", "স্প্রে করতে", "word"),
    ("chili_anthracnose", "Goal জাতীয়", "ধুতুরা জাতীয়", "word"),
    ("chili_anthracnose", "\nRe |", "\nহবে।", "word"),
    ("chili_mite", "প্রতি So লিটার পানিতে ro গ্রাম", "প্রতি ১০ লিটার পানিতে ২০ গ্রাম", "amount"),
    ("chili_mite", "বা aaa বা", "বা ক্যালথেন বা", "product"),
    ("chili_mite", "OW বার", "৩য় বার", "interval"),
    ("chili_mite", "করতে WI", "করতে হবে।", "word"),
    ("tomato_fruit_borer", "রিপকডর্", "রিপকর্ড", "product"),
    ("tomato_fruit_borer", "গ্রম্নপের", "গ্রুপের", "word"),
    ("tomato_fruit_borer", "পুরম্নষ", "পুরুষ", "word"),
    ("tomato_fruit_borer", "ÿেতে", "ক্ষেতে", "word"),
    ("tomato_fruit_borer", "পযার্য়ক্রমিকভাবে", "পর্যায়ক্রমিকভাবে", "word"),
    ("tomato_fruit_borer", "সবের্শষে", "সর্বশেষে", "word"),
    ("tomato_fruit_borer", "পূণার্ঙ্গ", "পূর্ণাঙ্গ", "word"),
    ("tomato_anthracnose", "কাবের্ন্ডাজিম", "কার্বেন্ডাজিম", "product"),
    ("tomato_anthracnose", "পূবের্", "পূর্বে", "word"),
]


def clean_bullets(text):
    # OCR reads the arrow bullet "➢" as ">", "D>" or "৯ " at line start
    return re.sub(r"(?m)^\s*(?:—\s*)?(?:D?>|৯(?= [\u0980-\u09FF]))\s*", "• ", text)


def main():
    log = []
    for doc, fname in SRC.items():
        # NFD on both sides: "য়" can be stored as one or two code points
        text = unicodedata.normalize("NFD", Path(f"data/extracted/{fname}").read_text())
        for d, wrong, right, kind in CORRECTIONS:
            if d != doc:
                continue
            wrong = unicodedata.normalize("NFD", wrong)
            right = unicodedata.normalize("NFD", right)
            n = text.count(wrong)
            if n == 0:
                raise SystemExit(f"Not found in {doc}: {wrong}")
            text = text.replace(wrong, right)
            log.append({"doc": doc, "wrong": wrong, "page_text": right,
                        "kind": kind, "times": n})
        if doc.startswith("chili"):
            text = clean_bullets(text)
        Path(f"data/verified/{doc}.txt").write_text(unicodedata.normalize("NFC", text))
    df = pd.DataFrame(log)
    df.to_csv("results/corrections_log.csv", index=False)
    print(f"{len(df)} corrections, {df['times'].sum()} replacements")
    print(df.groupby("kind")["times"].sum().to_string())


if __name__ == "__main__":
    main()
