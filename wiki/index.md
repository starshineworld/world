# Wiki — index

Entry point for "what do we know / what's decided?" Start here, not with grep.

## Knowledge layers
- **This wiki** — human-readable status (below).
- **Ontology** — structured truth / consistency oracle: `ontology/store.ttl` (query via `ontology/queries/examples.rq`).
- **RAG** — semantic search across the whole corpus: `python3 scripts/rag.py search "<question>"` (run `ingest` first / after big edits).

## Retrieval order
1. Open-ended ("do we know X?") → **RAG** → this index.
2. Structural ("what relates to / contradicts X?") → **ontology** SPARQL.
3. Verdict on an idea → `topics/canon-status.md` / `topics/dead-ends.md`.
4. Known path → Read. Exact string/name → grep (last resort).

## Topics
- [Canon status](topics/canon-status.md) — what is ratified
- [Open questions](topics/open-questions.md) — parked / undecided
- [Dead-ends](topics/dead-ends.md) — rejected ideas (do not re-litigate)
- [Glossary](topics/glossary.md) — coined terms of the universe
- [Atlas](topics/atlas.md) — топология: места (Система→Мир→Локаль), из канона и произведений
- [Chronicle](topics/chronicle.md) — хроника: датированные события

Source of truth: prose lives in `canon/`; this wiki and the ontology are kept in
sync with it by close-the-loop.
