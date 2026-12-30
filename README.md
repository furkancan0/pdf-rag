# PDF RAG

Ask questions about PDFs and get cited answers, with tables, figures and highlighted source passages.

**Stack:** FastAPI, ARQ + Redis, Postgres + pgvector, Docling + Tesseract, Ollama, React, Docker Compose, Kubernetes.

- Background ingestion with retries, duplicate detection and status tracking
- Hybrid search (vector + full text, RRF) with a cross-encoder reranker
- Image descriptions from a vision model, linked to text chunks
- Streaming chat, saved conversations and a PDF viewer
- Versioned evaluation pipeline with a fixed question set

## Run
See [START.md](START.md).

## Evaluate (optional, slow)
    docker compose run --rm eval --label my-change

Results are saved in `eval/runs/`. Scores come from a local LLM judge, so check them by hand.

## Tests
    python -m unittest discover tests

## Limitations
No authentication, single node, local file storage. Do not expose it publicly.
