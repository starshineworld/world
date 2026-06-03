#!/usr/bin/env python3
"""RAG over the world knowledge base.

Indexes the worldbuilding corpus (canon/, wiki/, proposals/, notes/, series/)
and answers open-ended "what do we know / has this been decided?" queries.

Usage:
    python3 scripts/rag.py ingest                 # build/rebuild the index
    python3 scripts/rag.py search "your question" # top-k semantic matches
    python3 scripts/rag.py search -k 8 "query"

Semantic mode uses sentence-transformers (all-MiniLM-L6-v2) if installed;
otherwise it falls back to a dependency-free keyword score so the tool always
works. The index lives in .rag/ (gitignored). Rebuild after major canon edits;
close-the-loop keeps wiki/ + ontology/ current, this keeps RAG current.
"""
from __future__ import annotations
import sys, os, re, json, glob, math, argparse
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAG_DIR = os.path.join(ROOT, ".rag")
EMB_PATH = os.path.join(RAG_DIR, "index.npz")
META_PATH = os.path.join(RAG_DIR, "meta.json")
CORPUS_DIRS = ["canon", "wiki", "proposals", "notes", "series"]
MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def _iter_md():
    for d in CORPUS_DIRS:
        for path in glob.glob(os.path.join(ROOT, d, "**", "*.md"), recursive=True):
            yield path


def _chunk(text: str):
    """Split markdown into chunks at headings; keep paragraphs together."""
    blocks, cur = [], []
    for line in text.splitlines():
        if line.startswith("#") and cur:
            blocks.append("\n".join(cur).strip())
            cur = [line]
        else:
            cur.append(line)
    if cur:
        blocks.append("\n".join(cur).strip())
    return [b for b in blocks if len(b) > 30]


def _load_corpus():
    chunks, meta = [], []
    for path in _iter_md():
        rel = os.path.relpath(path, ROOT)
        try:
            text = open(path, encoding="utf-8").read()
        except Exception:
            continue
        for i, ch in enumerate(_chunk(text)):
            chunks.append(ch)
            meta.append({"file": rel, "chunk": i, "preview": ch[:200].replace("\n", " ")})
    return chunks, meta


def _try_model():
    try:
        from sentence_transformers import SentenceTransformer  # type: ignore
        return SentenceTransformer(MODEL)
    except Exception:
        return None


def ingest():
    os.makedirs(RAG_DIR, exist_ok=True)
    chunks, meta = _load_corpus()
    if not chunks:
        print("No corpus yet (canon/ etc. are empty). Nothing to index.")
        json.dump({"mode": "empty", "meta": []}, open(META_PATH, "w"))
        return
    model = _try_model()
    if model is not None:
        import numpy as np
        emb = model.encode(chunks, normalize_embeddings=True, show_progress_bar=False)
        np.savez_compressed(EMB_PATH, emb=emb)
        json.dump({"mode": "semantic", "meta": meta}, open(META_PATH, "w"))
        print(f"Indexed {len(chunks)} chunks (semantic, {MODEL}).")
    else:
        json.dump({"mode": "keyword", "meta": meta, "chunks": chunks}, open(META_PATH, "w"))
        print(f"Indexed {len(chunks)} chunks (keyword fallback — "
              f"`pip install sentence-transformers` for semantic search).")


def search(query: str, k: int = 5):
    if not os.path.exists(META_PATH):
        print("No index. Run: python3 scripts/rag.py ingest", file=sys.stderr)
        sys.exit(1)
    data = json.load(open(META_PATH))
    mode, meta = data["mode"], data.get("meta", [])
    if mode == "empty":
        print("Index is empty (no canon yet).")
        return
    if mode == "semantic":
        import numpy as np
        model = _try_model()
        if model is None:
            print("Index is semantic but sentence-transformers is gone; re-ingest.", file=sys.stderr)
            sys.exit(1)
        emb = np.load(EMB_PATH)["emb"]
        q = model.encode([query], normalize_embeddings=True)[0]
        scores = emb @ q
        order = scores.argsort()[::-1][:k]
        ranked = [(float(scores[i]), meta[i]) for i in order]
    else:  # keyword
        chunks = data["chunks"]
        terms = [t for t in re.findall(r"\w+", query.lower()) if len(t) > 2]
        scored = []
        for i, ch in enumerate(chunks):
            counts = Counter(re.findall(r"\w+", ch.lower()))
            s = sum(math.log1p(counts[t]) for t in terms)
            if s:
                scored.append((s, meta[i]))
        ranked = sorted(scored, key=lambda x: x[0], reverse=True)[:k]
    if not ranked:
        print("No matches.")
        return
    for score, m in ranked:
        print(f"[{score:.3f}] {m['file']}#chunk{m['chunk']}\n    {m['preview']}\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("ingest")
    s = sub.add_parser("search")
    s.add_argument("-k", type=int, default=5)
    s.add_argument("query")
    a = ap.parse_args()
    if a.cmd == "ingest":
        ingest()
    else:
        search(a.query, a.k)


if __name__ == "__main__":
    main()
