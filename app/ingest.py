from pathlib import Path
import json
import re
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
PDF_PATH = ROOT / "knowledge_base" / "essentialmedicineslist2013_1.pdf"
DATA_PATH = ROOT / "data" / "chunks.json"


def clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    return re.sub(r"\s+", " ", text).strip()


def ingest_pdf() -> int:
    if not PDF_PATH.exists():
        raise FileNotFoundError(f"PDF not found: {PDF_PATH}")
    reader = PdfReader(str(PDF_PATH))
    chunks = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = clean_text(page.extract_text() or "")
        if not text:
            continue
        # Keep page-level chunks so citations point to the actual PDF page.
        chunks.append({"page": page_number, "text": text})
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    DATA_PATH.write_text(json.dumps(chunks, ensure_ascii=False, indent=2), encoding="utf-8")
    return len(chunks)


if __name__ == "__main__":
    count = ingest_pdf()
    print(f"Processed {count} PDF pages into {DATA_PATH}")
