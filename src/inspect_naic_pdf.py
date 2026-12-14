
import pdfplumber
from pathlib import Path

pdf_files = list(Path("data/raw").glob("*.pdf"))

if not pdf_files:
    raise FileNotFoundError("NAIC PDF not found in data/raw")

if len(pdf_files) > 1:
    raise ValueError("Multiple PDFs found. Keep only the NAIC report here.")

pdf_path = pdf_files[0]

print("Reading:", pdf_path.name)

with pdfplumber.open(pdf_path) as pdf:

    for page_no, page in enumerate(pdf.pages, start=1):

        text = page.extract_text() or ""

        if (
            "Table 1C" in text
            or "Table 26C" in text
        ):
            print("\n" + "=" * 60)
            print("PDF PAGE:", page_no)
            print("=" * 60)
            print(text[:6000])
