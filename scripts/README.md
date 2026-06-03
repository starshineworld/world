# scripts/

- **`rag.py`** — semantic search over the worldbuilding corpus (canon/, wiki/, proposals/, notes/, series/).
  - `python3 scripts/rag.py ingest` — build/rebuild the index into `.rag/` (gitignored).
  - `python3 scripts/rag.py search "has the magic system been decided?"`
  - Uses `sentence-transformers` (all-MiniLM-L6-v2) if installed; falls back to keyword scoring otherwise.
  - Rebuild after major canon edits. (Optional install: `pip install sentence-transformers numpy`.)

Future: an `ontology sync` helper that regenerates `ontology/store.ttl` rows from CANON verdicts.
