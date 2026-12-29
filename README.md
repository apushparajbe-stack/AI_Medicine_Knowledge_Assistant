# AI Medicine Knowledge Assistant (RAG learning project)

## What this project does

This Streamlit application searches the supplied **Essential Medicines List – Government of NCT of Delhi (2013)** PDF. It extracts page-level text, creates semantic embeddings, retrieves relevant PDF pages for a user query, and displays the matching text with its PDF page number.

**Important safety boundary:** this prototype is a document-retrieval demonstration. It does not diagnose a condition, decide which medicine a person should take, prescribe, or provide a dosage. A symptom-to-medicine decision cannot safely be derived from this PDF alone. The PDF is from 2013 and is not a current clinical guideline. Consult a qualified doctor or pharmacist for medical decisions. For possible emergencies, seek urgent medical care.

## Project structure

```text
AI_Medicine_Knowledge_Assistant/
├── app/
│   ├── __init__.py
│   ├── main.py          # Streamlit user interface
│   ├── ingest.py        # Extract text and preserve PDF page numbers
│   ├── retrieval.py     # Sentence-transformer semantic retrieval
│   └── safety.py        # Basic emergency phrase flagging
├── data/                # Generated chunks.json is stored here
├── knowledge_base/
│   └── essentialmedicineslist2013_1.pdf
├── tests/
│   └── test_safety.py
├── requirements.txt
└── README.md
```

## Run on Windows using PyCharm

1. Extract the ZIP and open the `AI_Medicine_Knowledge_Assistant` folder in PyCharm.
2. Open the PyCharm Terminal in the project root.
3. Create and activate a virtual environment:

   ```powershell
   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

   The first installation can take time because PyTorch and sentence-transformers are sizeable packages. The embedding model is downloaded the first time the app runs.

5. Extract the PDF text into page-level chunks:

   ```powershell
   python -m app.ingest
   ```

6. Start the application:

   ```powershell
   streamlit run app/main.py
   ```

7. Open the local URL printed in the terminal (normally `http://localhost:8501`).

## Run tests

```powershell
pytest -q
```

## How the RAG flow works

1. **Ingestion:** `app/ingest.py` reads the PDF and stores extracted text with its original page number.
2. **Embedding:** `app/retrieval.py` uses `all-MiniLM-L6-v2` to convert each page and the user's query into vectors.
3. **Retrieval:** cosine similarity ranks the most relevant PDF pages.
4. **Grounded display:** the app shows the original retrieved text and PDF page number instead of asking an LLM to invent a treatment recommendation.
5. **Safety:** `app/safety.py` flags a small set of emergency phrases. This is only a basic demonstration and cannot detect every emergency.

## Limitations and next development steps

- PDF text extraction and semantic search quality depend on the PDF layout and extracted text.
- The emergency phrase list is not a validated triage system.
- No personal health information is persisted by this starter application.
- Before any real-world deployment, obtain current authoritative clinical sources, clinical and regulatory review, privacy/security review, validated triage logic, and a qualified human-in-the-loop workflow.
- Add automated tests for PDF ingestion, retrieval relevance, page citations, prompt injection, and safety behavior before expanding the system.
