# RYUJIN — Data Engineering Specification

- **Pipeline (`src/ryujin/data.py`):**
  1. **Ingestion & Provenance:** Reads JSONL records with explicit `id`, `domain`, `language`, `license`, and `source` fields.
  2. **Cleaning & PII Scrubbing:** Normalizes Unicode (`NFC`), strips control characters, and rejects records matching secret/PII patterns (`ghp_`, `sk-`, user-home paths, etc.).
  3. **Exact Deduplication:** SHA-256 content hashing over normalized text.
  4. **Deterministic Train/Val Split:** Hash-bucketed `90% / 10%` split with saved `dataset_manifest.json` (hashes, counts, domain distribution).
- **Local M3 Prototype Corpus:** Original RYUJIN-authored seed corpus covering RYUJIN personality (English, Hindi Devanagari, Hinglish), technical reasoning, math, and Python coding (`04_DATA_ENGINEERING/ryujin_proto_corpus.jsonl`).
