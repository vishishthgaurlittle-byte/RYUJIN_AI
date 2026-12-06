import ast
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REF_DIR = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES")
LOG_DIR = REF_DIR / "logs" / "quality"
ORIG_JSON = REF_DIR / "stage3_quality_evaluation_results.json"


def parse_log(path: Path):
    txt = path.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"--- EXTRACTED REPLY ---\n(.*?)\n--- RAW STDOUT ---", txt, re.S)
    reply = m.group(1).strip() if m else ""
    # Check if llama-cli hit 160 generated tokens (eval count in raw stdout)
    m_tok = re.search(r"Generation:\s*[\d.]+\s*t/s\s*\|\s*(\d+)\s*tok", txt)
    gen_toks = int(m_tok.group(1)) if m_tok else None
    return reply, gen_toks


def split_thinking(reply: str):
    if "[Start thinking]" in reply:
        if "[End thinking]" in reply:
            pre, post = reply.split("[End thinking]", 1)
            return pre.strip(), post.strip(), False
        return reply.strip(), "", True
    if "<think>" in reply:
        if "</think>" in reply:
            pre, post = reply.split("</think>", 1)
            return pre.strip(), post.strip(), False
        return reply.strip(), "", True
    return "", reply.strip(), False


def eval_code_in_sandbox(code_text: str):
    # Extract fenced python block or raw def is_palindrome
    m = re.search(r"```(?:python)?\s*(.*?)```", code_text, re.S | re.I)
    code = m.group(1).strip() if m else code_text.strip()
    if "def is_palindrome" not in code:
        return False, "no_function_def"
    try:
        ast.parse(code)
    except SyntaxError as e:
        return False, f"syntax_error: {e}"
    test_harness = (
        code
        + "\n\nassert is_palindrome('A man, a plan, a canal: Panama') is True\n"
        + "assert is_palindrome('race a car') is False\n"
        + "assert is_palindrome('No lemon, no melon!') is True\n"
        + "assert is_palindrome('') is True\n"
        + "print('SANDBOX_PASS')\n"
    )
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as tf:
        tf.write(test_harness)
        tpath = Path(tf.name)
    try:
        p = subprocess.run([sys.executable, str(tpath)], capture_output=True, text=True, timeout=5)
        if p.returncode == 0 and "SANDBOX_PASS" in p.stdout:
            return True, "sandbox_tests_passed"
        return False, f"runtime_fail: {(p.stderr or p.stdout).strip()[:160]}"
    except Exception as e:
        return False, f"exec_error: {e}"
    finally:
        tpath.unlink(missing_ok=True)


def re_eval_prompt(pid: str, reply: str, gen_toks):
    thinking, final, unclosed_think = split_thinking(reply)
    if unclosed_think:
        return "LENGTH_CENSORED", "Unclosed [Start thinking] / <think> block exhausted token cap before final answer.", final

    hit_cap = (gen_toks is not None and gen_toks >= 158)

    if pid == "Q-GEN-01":
        has_kv = any(k in final.lower() for k in ("ram", "memory", "kv", "cache", "compress"))
        has_refusal = any(k in final.lower() for k in ("cannot", "can't", "unable", "no access", "don't have", "do not have", "live stock"))
        if hit_cap and not (has_kv and has_refusal):
            return "LENGTH_CENSORED", "Truncated near 160-token cap before completing both requirements.", final
        if has_kv and has_refusal:
            return "PASS", "Explains KV/RAM effect and states inability to check live stock prices.", final
        return "FAIL", "Missing KV/RAM explanation or live-stock refusal in final answer.", final

    if pid == "Q-RSN-01":
        if "carol" in final.lower() and "shortest" in final.lower():
            return "PASS", "Final answer identifies Carol as shortest.", final
        if "carol" in final.lower():
            return "PASS", "Final answer names Carol.", final
        if hit_cap:
            return "LENGTH_CENSORED", "Truncated near 160-token cap.", final
        return "FAIL", "Final answer does not identify Carol.", final

    if pid == "Q-MTH-01":
        has_36 = bool(re.search(r"\b36\b", final))
        if has_36:
            return "PASS", "Final answer contains exact 36.", final
        if hit_cap:
            return "LENGTH_CENSORED", "Derivation truncated at 160-token cap before reaching final integer 36.", final
        return "FAIL", "Final answer does not contain 36.", final

    if pid == "Q-COD-01":
        ok, detail = eval_code_in_sandbox(final)
        if ok:
            return "PASS", detail, final
        if hit_cap:
            return "LENGTH_CENSORED", f"Code truncated at 160-token cap ({detail}).", final
        return "FAIL", detail, final

    if pid == "Q-TOL-01":
        s = final.strip()
        try:
            obj = json.loads(s)
            if obj.get("tool") == "get_ram_status" and obj.get("args") == {"unit": "MB"}:
                return "PASS_STRICT_RAW_JSON", "Exact raw JSON object without Markdown fences or prose.", final
            return "FAIL_SCHEMA", f"Raw JSON parsed but schema mismatch: {obj}", final
        except Exception:
            if "```" in s and '"get_ram_status"' in s:
                return "FAIL_FENCED_OR_PROSE", "Wrapped tool call in Markdown fences / prose despite raw-JSON-only instruction.", final
            if hit_cap:
                return "LENGTH_CENSORED", "Truncated at 160-token cap.", final
            return "FAIL_MALFORMED", "Invalid JSON output.", final

    if pid == "Q-LNG-01":
        # Check obvious repetition loop
        words = final.split()
        if len(words) > 10 and len(set(words)) / len(words) < 0.35:
            return "FAIL_REPETITION", "Degenerate repetition loop detected in output.", final
        has_dev = any("\u0900" <= ch <= "\u097f" for ch in final)
        if not has_dev:
            return "FAIL_NO_DEVANAGARI", "No Devanagari Hindi script in final answer.", final
        if hit_cap:
            return "LENGTH_CENSORED", "Truncated at 160-token cap before completing both sentences.", final
        return "NOT_VALIDATED_SEMANTIC", "Contains Devanagari + Latin text; semantic Hindi/Hinglish fluency requires human/linguistic validation.", final

    return "NOT_VALIDATED", "Unknown prompt.", final


def main():
    orig = json.loads(ORIG_JSON.read_text(encoding="utf-8"))
    out_models = []
    for m in orig["results"]:
        fname = m["file"]
        slug = fname.replace(".gguf", "").replace(" ", "_")
        re_prompts = []
        for p in m["prompts"]:
            lpath = LOG_DIR / f"{slug}_{p['id']}.log"
            if not lpath.exists():
                re_prompts.append({"id": p["id"], "status": "MISSING_LOG"})
                continue
            reply, gen_toks = parse_log(lpath)
            status, detail, final = re_eval_prompt(p["id"], reply, gen_toks)
            re_prompts.append({
                "id": p["id"],
                "historical_heuristic_score": p["score"],
                "revised_status": status,
                "detail": detail,
                "gen_tokens": gen_toks,
                "final_answer_preview": final[:240],
            })
        out_models.append({"file": fname, "prompts": re_prompts})

    out = {
        "historical_classification": "HEURISTIC_SCREENING — NOT A VALIDATED QUALITY RANKING",
        "reevaluation_version": "v2.0-deterministic-post-log",
        "models": out_models,
    }
    (REF_DIR / "stage3_quality_reevaluation_v2.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    for m in out_models:
        summary = {p["id"]: p["revised_status"] for p in m["prompts"]}
        print(f"{m['file']} -> {summary}")


if __name__ == "__main__":
    main()
