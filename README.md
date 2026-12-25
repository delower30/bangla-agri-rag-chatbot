# Bangla Agri RAG Chatbot (work in progress)

A chatbot that answers Bangladeshi farmers' questions about **green chili and papaya** from government extension documents (DAE, AIS), in Bangla, with the source for every answer. When the documents don't contain the answer, it should say so and not guess, especially for pesticide and fertilizer doses.

**Status:** Step 1 of 4 is done (getting reliable text out of the documents). This README is updated after each step.

| Step | What | Status |
|---|---|---|
| 1 | Extract Bangla text from government PDFs and check dose information | ✅ Done |
| 2 | Split text into chunks, keyword (BM25) retrieval baseline | ⏳ Next |
| 3 | 30-question test set (25 answerable, 5 not in the documents) | ⏳ |
| 4 | Compare plain LLM vs RAG on raw text vs RAG on fixed text | ⏳ |

## Step 1 result: government Bangla PDFs lose their dose information

The DAE plant-protection leaflets are the documents a chatbot would need for pesticide doses. Standard text extraction (`pdftotext`, which most RAG tutorials use) returns **none** of their dose information:

- Some leaflets use fonts with no usable text layer, so almost nothing comes out.
- Others use the legacy SutonnyMJ (Bijoy) encoding, so "টমেটোর ফল ছিদ্রকারী পোকা" comes out as `U‡g‡Uvi dj wQ`ªKvix †cvKv`.

I wrote down **60 dose items** by hand from the page images of 5 leaflets: amounts (e.g. "প্রতি ১০ লিটার পানিতে ২০ গ্রাম"), intervals ("৭ দিন পর ৩য় বার") and product names. Then I checked whether each item appears exactly in the extracted text.

| Text version | Dose items found exactly |
|---|---|
| Standard extraction (`pdftotext`) | **0 / 60 (0%)** |
| Bangla OCR (Tesseract) or SutonnyMJ → Unicode converter | **51 / 60 (85%)** |
| After logged manual correction against the page images | 60 / 60 |

By type, OCR/conversion got **92%** of amounts, **89%** of intervals and **78%** of product names right.

**The errors are in the places that matter most.** Examples from the chili mite leaflet:

| Printed on the page | Read by OCR |
|---|---|
| প্রতি **১০** লিটার পানিতে **২০** গ্রাম থিয়োভিট বা **ক্যালথেন** | প্রতি **So** লিটার পানিতে **ro** গ্রাম থিয়োভিট বা **aaa** |
| ৭ দিন পর **৩য়** বার | ৭ দিন পর **OW** বার |

So OCR alone is not safe for a chatbot that gives dose advice. Every correction is listed in [`results/corrections_log.csv`](results/corrections_log.csv), and the full audit output is in [`results/audit_output.txt`](results/audit_output.txt).

### Limitations of this step
- **The 100% is not a result.** I wrote the reference list and made the corrections myself, so the corrected text matches by construction. The meaningful numbers are 0% and 85%.
- **Only dose items were checked (60 items), not every word.** Ordinary words may still contain errors.
- **5 leaflets is a small sample.** It shows the problem is real, not how common it is across all government documents.

## Documents

| File | Source | Crop | How the text was extracted |
|---|---|---|---|
| `chili_fruit_borer.pdf` | DAE Plant Protection Wing leaflet | Chili | OCR |
| `chili_anthracnose.pdf` | DAE Plant Protection Wing leaflet | Chili | OCR |
| `chili_mite.pdf` | DAE Plant Protection Wing leaflet | Chili | OCR |
| `tomato_fruit_borer.pdf` | DAE Plant Protection Wing leaflet | Tomato | SutonnyMJ converter |
| `tomato_anthracnose.pdf` | DAE Plant Protection Wing leaflet | Tomato | SutonnyMJ converter |

The two tomato leaflets are deliberate **distractors**. Chili and tomato fruit borer are the same pest (*Helicoverpa armigera*), but the leaflets recommend different products and doses. A good retriever must not answer a chili question with the tomato dose.

Web pages from AIS e-Krishi and Krishi Kotha (chili and papaya cultivation and diseases) will be added to the corpus in step 2. The leaflets are public extension materials; copyright stays with the original publishers.

## How to run

Needs `poppler-utils`, `tesseract` with the Bengali model (`ben.traineddata` from [tessdata_best](https://github.com/tesseract-ocr/tessdata_best)), and Python packages in `requirements.txt`.

```bash
pip install -r requirements.txt
python src/extract.py   # OCR + SutonnyMJ conversion -> data/extracted/
python src/verify.py    # logged manual corrections -> data/verified/
python src/audit.py     # dose audit -> results/
```

Run the scripts from the project root.

## Project structure

```
bangla-agri-rag-chatbot/
├── README.md
├── requirements.txt
├── data/
│   ├── raw/          # original PDF leaflets
│   ├── extracted/    # text after OCR / SutonnyMJ conversion
│   └── verified/     # text after manual correction
├── src/
│   ├── extract.py    # step 1: get text out of the PDFs
│   ├── dose_truth.py # 60 dose items written from the page images
│   ├── verify.py     # logged corrections
│   └── audit.py      # dose audit
└── results/
    ├── dose_audit.csv
    ├── corrections_log.csv
    └── audit_output.txt
```
