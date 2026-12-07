"""Data cleaning, PII scrubbing, deduplication, and manifest pipeline for RYUJIN."""

import hashlib
import json
import re
import unicodedata
from pathlib import Path

SECRET_RE = re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|C:\\Users\\)")


def clean_text(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    return "".join(ch for ch in text if ch in ("\n", "\t") or ord(ch) >= 32).strip()


def process_corpus(jsonl_path: Path, out_dir: Path) -> dict[str, object]:
    """Clean, scrub, deduplicate, and deterministically split (90/10) a JSONL corpus."""
    out_dir.mkdir(parents=True, exist_ok=True)
    seen_hashes: set[str] = set()
    train_records: list[dict] = []
    val_records: list[dict] = []
    rejected = {"empty": 0, "pii_secret": 0, "duplicate": 0}

    for line in jsonl_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        txt = clean_text(rec.get("text", ""))
        if not txt:
            rejected["empty"] += 1
            continue
        if SECRET_RE.search(txt):
            rejected["pii_secret"] += 1
            continue
        h = hashlib.sha256(txt.encode("utf-8")).hexdigest()
        if h in seen_hashes:
            rejected["duplicate"] += 1
            continue
        seen_hashes.add(h)
        rec["text"] = txt
        rec["sha256"] = h
        if int(h[:8], 16) % 10 == 0:
            val_records.append(rec)
        else:
            train_records.append(rec)

    if not val_records and len(train_records) > 1:
        val_records.append(train_records.pop())

    (out_dir / "train.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in train_records) + "\n", encoding="utf-8")
    (out_dir / "val.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in val_records) + "\n", encoding="utf-8")

    manifest = {
        "source": str(jsonl_path.name),
        "train_count": len(train_records),
        "val_count": len(val_records),
        "rejected": rejected,
        "train_sha256": hashlib.sha256((out_dir / "train.jsonl").read_bytes()).hexdigest().upper(),
        "val_sha256": hashlib.sha256((out_dir / "val.jsonl").read_bytes()).hexdigest().upper(),
    }
    (out_dir / "dataset_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest
