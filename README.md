# PDF RAG API

    docker compose up --build

## Frontend
- `answer` is Markdown. Image paths are relative, so prefix the API origin.
- `sources[].images[].url` and `sources[].tables_html[]` are for display. Sanitize the table HTML (e.g. DOMPurify).

## Notes
- Embeddings use `nomic-embed-text` (768 dimensions), because qwen2.5vl is a vision chat model, not an embedding model.
- The first run downloads the Ollama, Docling and tokenizer models.
- There is no authentication; keep it on a trusted network.
- On CPU, image descriptions are slow. A job is limited to about an hour per attempt.

## Evaluation
    docker compose up -d --build
    docker compose run --rm eval --label baseline
    CHUNK_TOKENS=256 docker compose up -d --build && docker compose run --rm eval --label chunk256

- Each run creates `eval/runs/vNNN/` (results.csv, report.md, config.json) and adds a row to `eval/history.csv`.
- Re-indexing is automatic when the embedding model, chunk size, tokenizer, LLM or ingest code changes. `--reindex` forces it.
- Scores come from a fixed judge model, separate from the LLM under test. Keep it unchanged between runs you compare.
- Judge scores are estimates. Correct any in a run's results.csv, then run `docker compose run --rm eval --rescore 1`.
- A different embedding dimension needs `EMBED_DIM` and a fresh database: `docker compose exec postgres psql -U rag -c "drop table images, chunks, documents"`.
- `PAGE_FIXES` in `eval/run.py` corrects page numbers for the diagnostic `page_hit` column only.

## Web app
`docker compose up -d --build`, then open http://localhost:5173. Re-index documents added earlier to get highlights.
This runs the Vite development server; there is no authentication.
