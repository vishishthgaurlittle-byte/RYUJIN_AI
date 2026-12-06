import csv
import json
import re
import subprocess
from pathlib import Path

MODELS_DIR = Path(r"A:\MASTER AI\Models")
RUNTIME_DIR = Path(r"A:\MASTER AI\RYUJIN_AI\03_TOOLS\STAGE_03_LLAMA_CPP_PORTABLE\extracted")
OUT_DIR = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES")
LLAMA_TOKENIZE = RUNTIME_DIR / "llama-tokenize.exe"

PROBES = [
    ("EN", "English", "Explain why quantizing KV-cache memory from FP16 to Q8_0 saves RAM at 2048 context length."),
    ("HI_DEV", "Hindi (Devanagari)", "समझाएं कि 2048 कॉन्टेक्स्ट लंबाई पर FP16 से Q8_0 में KV-कैश मेमोरी को क्वांटाइज़ करने से RAM क्यों बचती है।"),
    ("HINGLISH", "Hinglish (Latin)", "Samjhao ki 2048 context length par FP16 se Q8_0 mein KV-cache memory quantize karne se RAM kaise bachti hai."),
    ("CODEMIX", "Code-Mixed Hinglish + Python", "Is `for i in range(10):` loop ko optimize karke fast banao aur `kv_bytes` calculation explain karo."),
]

MODELS = [
    "qwen3-0.6b-q4_k_m.gguf",
    "Qwen3-0.6B-tools-Q4_K_M.gguf",
    "qwen2.5-1.5b-instruct-q4_k_m.gguf",
    "Qwen2.5-Coder-1.5B-Instruct-Q3_K_M.gguf",
    "Qwen2.5-Math-1.5B-Instruct-Q4_K_M.gguf",
    "Qwen3-1.7B-Q3_K_M.gguf",
    "Qwen3-1.7B-Q4_K_M.gguf",
    "SmolLM2-1.7B-Instruct-Q4_K_M.gguf",
    "qwen2.5-coder-3b-instruct-q4_k_m (1).gguf",
    "Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf",
    "phi-4-mini-instruct-q4_k_m.gguf",
    "Qwen3-4B-Q4_K_S.gguf",
    "Qwen3-4B-Q4_K_M.gguf",
    "Qwen3-ASR-0.6B-Q8_0.gguf",
    "qwen3-embedding-0.6b-q8_0.gguf",
]


def tokenize_text(model_path: Path, text: str):
    cmd = [str(LLAMA_TOKENIZE), "-m", str(model_path), "-p", text, "--ids"]
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
    m = re.search(r"\[([0-9,\s]*)\]", p.stdout)
    if not m:
        return None, p.returncode, p.stderr
    raw = m.group(1).strip()
    ids = [int(x.strip()) for x in raw.split(",") if x.strip()] if raw else []
    return ids, p.returncode, ""


def main():
    results = []
    csv_rows = []
    for fname in MODELS:
        mpath = MODELS_DIR / fname
        en_tokens = None
        model_probes = []
        for pid, lang, text in PROBES:
            ids, rc, err = tokenize_text(mpath, text)
            if ids is None:
                model_probes.append({"probe_id": pid, "language": lang, "status": "ERROR", "error": err[:200]})
                continue
            tok_cnt = len(ids)
            if pid == "EN":
                en_tokens = tok_cnt
            words = len(text.split())
            chars = len(text)
            utf8_b = len(text.encode("utf-8"))
            rel_exp = round(tok_cnt / en_tokens, 3) if (en_tokens and tok_cnt) else None
            row = {
                "probe_id": pid,
                "language": lang,
                "token_count": tok_cnt,
                "char_count": chars,
                "utf8_bytes": utf8_b,
                "word_count": words,
                "chars_per_token": round(chars / tok_cnt, 3) if tok_cnt else None,
                "bytes_per_token": round(utf8_b / tok_cnt, 3) if tok_cnt else None,
                "tokens_per_word": round(tok_cnt / words, 3) if words else None,
                "relative_expansion_vs_en": rel_exp,
                "first_5_ids": ids[:5],
            }
            model_probes.append(row)
            csv_rows.append([
                fname, pid, lang, tok_cnt, chars, utf8_b, words,
                row["chars_per_token"], row["bytes_per_token"], row["tokens_per_word"], rel_exp,
            ])
        results.append({"file": fname, "status": "TESTED", "probes": model_probes})
        print(f"[TOK] {fname} -> " + ", ".join(f"{x['probe_id']}={x.get('token_count')}" for x in model_probes), flush=True)

    out_obj = {
        "script_version": "v1.0-llama-tokenize-b13024",
        "probes": [{"id": p[0], "language": p[1], "text": p[2]} for p in PROBES],
        "results": results,
    }
    (OUT_DIR / "stage3_tokenizer_fertility_results.json").write_text(json.dumps(out_obj, indent=2, ensure_ascii=False), encoding="utf-8")
    with (OUT_DIR / "stage3_tokenizer_fertility_results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["file", "probe_id", "language", "token_count", "char_count", "utf8_bytes", "word_count", "chars_per_token", "bytes_per_token", "tokens_per_word", "relative_expansion_vs_en"])
        w.writerows(csv_rows)
    print("TOKENIZER_FERTILITY_DONE", flush=True)


if __name__ == "__main__":
    main()
