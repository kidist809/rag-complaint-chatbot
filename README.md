# RAG Complaint Chatbot — CrediTrust Financial

An AI-powered internal tool that transforms raw CFPB customer complaint data into actionable insights using Retrieval-Augmented Generation (RAG).

## Project Structure

```
rag-complaint-chatbot/
├── .github/workflows/unittests.yml   # CI pipeline
├── data/
│   ├── raw/                          # Original CFPB dataset (not committed)
│   └── processed/                    # Cleaned, filtered dataset
├── vector_store/                     # Persisted FAISS index + chunk metadata
├── notebooks/
│   ├── 01_eda_preprocessing.ipynb    # Task 1 — EDA & preprocessing
│   └── 02_chunking_embedding.ipynb   # Task 2 — Chunking, embedding, indexing
├── src/
│   └── preprocess.py                 # Reusable cleaning & filtering logic
├── tests/
│   └── test_preprocess.py            # Unit tests
├── app.py                            # Gradio chat interface (Task 4)
└── requirements.txt
```

## Setup

```bash
pip install -r requirements.txt
```

## Running Notebooks

```bash
jupyter notebook notebooks/
```

Run in order:
1. `01_eda_preprocessing.ipynb` — downloads the CFPB dataset, performs EDA, saves `data/processed/filtered_complaints.csv`
2. `02_chunking_embedding.ipynb` — builds the FAISS vector store in `vector_store/`

## Running Tests

```bash
python -m pytest tests/ -v
```

## Data

Source: [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/)

Target product categories:
- Credit Card
- Personal Loan
- Savings Account
- Money Transfer

## Progress

| Task | Status |
|---|---|
| Task 1 — EDA & Preprocessing | ✅ Complete |
| Task 2 — Chunking & Embedding | ✅ Complete |
| Task 3 — RAG Core Logic | 🔄 In Progress |
| Task 4 — Chat Interface | 🔄 In Progress |
