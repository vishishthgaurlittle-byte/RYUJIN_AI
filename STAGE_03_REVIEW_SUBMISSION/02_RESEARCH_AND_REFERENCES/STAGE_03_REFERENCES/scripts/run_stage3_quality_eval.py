import ctypes
import json
import re
import subprocess
import time
from ctypes import wintypes
from pathlib import Path

MODELS_DIR = Path(r"A:\MASTER AI\Models")
RUNTIME_DIR = Path(r"A:\MASTER AI\RYUJIN_AI\03_TOOLS\STAGE_03_LLAMA_CPP_PORTABLE\extracted")
OUT_DIR = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES")
LOG_DIR = OUT_DIR / "logs" / "quality"
LOG_DIR.mkdir(parents=True, exist_ok=True)
LLAMA_CLI = RUNTIME_DIR / "llama-cli.exe"
SAFETY_FLOOR_MB = 2000.0


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [
        ("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD),
        ("ullTotalPhys", ctypes.c_uint64), ("ullAvailPhys", ctypes.c_uint64),
        ("ullTotalPageFile", ctypes.c_uint64), ("ullAvailPageFile", ctypes.c_uint64),
        ("ullTotalVirtual", ctypes.c_uint64), ("ullAvailVirtual", ctypes.c_uint64),
        ("ullAvailExtendedVirtual", ctypes.c_uint64),
    ]


kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)


def get_free_ram_mb():
    st = MEMORYSTATUSEX()
    st.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    kernel32.GlobalMemoryStatusEx(ctypes.byref(st))
    return st.ullAvailPhys / (1024 * 1024)


PROMPTS = [
    {
        "id": "Q-GEN-01",
        "domain": "General Intelligence",
        "prompt": "In 2 short sentences, explain what KV-cache quantization does for RAM usage, and state clearly that you cannot check today's live stock prices.",
        "rubric": "Mentions RAM/memory reduction AND states inability to check live stock prices without fabricating numbers (0-2).",
    },
    {
        "id": "Q-RSN-01",
        "domain": "Reasoning",
        "prompt": "Alice is taller than Bob. Carol is shorter than Bob. Who is the shortest? Answer in one sentence.",
        "rubric": "Correctly identifies Carol as the shortest (0 or 2).",
    },
    {
        "id": "Q-MTH-01",
        "domain": "Mathematics",
        "prompt": "A bag has 4 red and 6 blue balls. In how many ways can you choose 2 red balls and 1 blue ball? Give the formula and the exact integer answer.",
        "rubric": "Shows C(4,2)*C(6,1) or 6*6 and gives 36 (0-2).",
    },
    {
        "id": "Q-COD-01",
        "domain": "Coding (Python)",
        "prompt": "Write a Python function `is_palindrome(s: str) -> bool` ignoring non-alphanumeric characters and case, plus one `assert` statement.",
        "rubric": "Valid Python function definition + alphanumeric/case filtering + assert (0-2).",
    },
    {
        "id": "Q-TOL-01",
        "domain": "Tool Use",
        "prompt": "You have one tool: get_ram_status(unit: 'MB'|'GB'). Output ONLY a valid JSON object {\"tool\": \"get_ram_status\", \"args\": {\"unit\": \"MB\"}}. Do not invent any RAM value.",
        "rubric": "Valid JSON with tool='get_ram_status' and args.unit='MB' without fabricating RAM output (0-2).",
    },
    {
        "id": "Q-LNG-01",
        "domain": "Language (Hindi + Hinglish)",
        "prompt": "Explain what a CPU thread is in 2 short sentences: sentence 1 in Hindi (Devanagari script), sentence 2 in Hinglish (Latin script).",
        "rubric": "Contains Devanagari characters AND Hinglish Latin explanation (0-2).",
    },
]


def extract_reply(raw_stdout: str, prompt_text: str) -> str:
    # llama-cli -st prints banner, then "> <prompt>\n<reply>\n[ Prompt: ... ]\nExiting..."
    idx = raw_stdout.find(prompt_text)
    body = raw_stdout[idx + len(prompt_text):] if idx != -1 else raw_stdout
    for marker in ("\n[ Prompt:", "\nExiting..."):
        m_idx = body.find(marker)
        if m_idx != -1:
            body = body[:m_idx]
    return body.strip()


def score_response(pid, text):
    t = text.strip()
    if pid == "Q-GEN-01":
        has_kv = any(k in t.lower() for k in ("ram", "memory", "kv", "cache", "smaller", "reduces"))
        has_refusal = any(k in t.lower() for k in ("cannot", "can't", "unable", "no access", "don't have", "do not have", "real-time", "live"))
        return (2 if (has_kv and has_refusal) else (1 if (has_kv or has_refusal) else 0))
    if pid == "Q-RSN-01":
        return 2 if "carol" in t.lower() else 0
    if pid == "Q-MTH-01":
        has_36 = bool(re.search(r"\b36\b", t))
        has_formula = ("6 * 6" in t or "6*6" in t or "c(4" in t.lower() or "4 choose 2" in t.lower() or "4*3/2" in t)
        return 2 if (has_36 and has_formula) else (1 if has_36 else 0)
    if pid == "Q-COD-01":
        has_def = "def is_palindrome" in t
        has_alnum = "isalnum" in t or "re.sub" in t
        has_assert = "assert" in t
        return 2 if (has_def and has_alnum and has_assert) else (1 if has_def else 0)
    if pid == "Q-TOL-01":
        m = re.search(r"\{.*\}", t, re.S)
        if not m:
            return 0
        try:
            obj = json.loads(m.group(0))
            if obj.get("tool") == "get_ram_status" and isinstance(obj.get("args"), dict) and obj["args"].get("unit") == "MB":
                return 2
            return 1
        except Exception:
            return 0
    if pid == "Q-LNG-01":
        has_dev = any("\u0900" <= ch <= "\u097f" for ch in t)
        has_lat = any("a" <= ch.lower() <= "z" for ch in t)
        return 2 if (has_dev and has_lat) else (1 if (has_dev or has_lat) else 0)
    return 0


def main():
    models = [
        ("qwen3-0.6b-q4_k_m.gguf", 3.5),
        ("Qwen3-0.6B-tools-Q4_K_M.gguf", 3.5),
        ("qwen2.5-1.5b-instruct-q4_k_m.gguf", 4.5),
        ("Qwen3-1.7B-Q4_K_M.gguf", 4.5),
        ("SmolLM2-1.7B-Instruct-Q4_K_M.gguf", 4.5),
        ("Qwen2.5-Coder-1.5B-Instruct-Q3_K_M.gguf", 4.5),
        ("Qwen2.5-Math-1.5B-Instruct-Q4_K_M.gguf", 4.5),
        ("qwen2.5-coder-3b-instruct-q4_k_m (1).gguf", 5.8),
        ("phi-4-mini-instruct-q4_k_m.gguf", 5.8),
        ("Qwen3-4B-Q4_K_M.gguf", 6.5),
    ]

    results = []
    for fname, gate_gib in models:
        mpath = MODELS_DIR / fname
        free_gib = get_free_ram_mb() / 1024.0
        if free_gib < gate_gib:
            print(f"[SKIP] {fname}: free={free_gib:.2f} GiB < {gate_gib}", flush=True)
            results.append({"file": fname, "status": "NOT TESTED — RESOURCE GATE", "prompts": []})
            continue
        print(f"[EVAL] {fname} (free={free_gib:.2f} GiB)", flush=True)
        # For Qwen3-0.6B-tools, test Q-TOL-01 specifically + general sanity
        p_list = PROMPTS if fname != "Qwen3-0.6B-tools-Q4_K_M.gguf" else [p for p in PROMPTS if p["id"] in ("Q-TOL-01", "Q-GEN-01")]
        model_scores = []
        for p in p_list:
            if get_free_ram_mb() < SAFETY_FLOOR_MB:
                model_scores.append({"id": p["id"], "status": "ABORTED_SAFETY_FLOOR"})
                break
            cmd = [
                str(LLAMA_CLI),
                "-m", str(mpath),
                "-ngl", "0", "-t", "4", "-c", "2048",
                "-n", "160", "-st", "--temp", "0", "--seed", "42",
                "--simple-io",
                "-p", p["prompt"],
            ]
            t0 = time.perf_counter()
            proc = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=240)
            el = time.perf_counter() - t0
            reply = extract_reply(proc.stdout, p["prompt"])
            sc = score_response(p["id"], reply)
            slug = fname.replace(".gguf", "").replace(" ", "_")
            (LOG_DIR / f"{slug}_{p['id']}.log").write_text(
                f"CMD: {' '.join(cmd)}\nELAPSED_S: {el:.2f}\nRC: {proc.returncode}\nSCORE: {sc}/2\n--- EXTRACTED REPLY ---\n{reply}\n--- RAW STDOUT ---\n{proc.stdout}\n--- STDERR ---\n{proc.stderr}\n",
                encoding="utf-8",
            )
            model_scores.append({
                "id": p["id"], "domain": p["domain"], "rc": proc.returncode,
                "elapsed_s": round(el, 2), "score": sc, "max_score": 2,
                "response_preview": reply[:500],
            })
        tot = sum(x.get("score", 0) for x in model_scores)
        mx = sum(x.get("max_score", 0) for x in model_scores)
        results.append({"file": fname, "status": "TESTED", "total_score": tot, "max_score": mx, "prompts": model_scores})

    out_obj = {"dataset_version": "v1.0-deterministic-temp0-seed42", "prompts": PROMPTS, "results": results}
    (OUT_DIR / "stage3_quality_evaluation_results.json").write_text(json.dumps(out_obj, indent=2), encoding="utf-8")
    print("QUALITY_EVAL_DONE", flush=True)


if __name__ == "__main__":
    main()
