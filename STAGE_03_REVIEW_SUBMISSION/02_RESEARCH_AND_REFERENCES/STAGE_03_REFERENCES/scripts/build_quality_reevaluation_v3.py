import json
import re
from pathlib import Path

REF_DIR = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES")
V2_PATH = REF_DIR / "stage3_quality_reevaluation_v2.json"
LOG_DIR = REF_DIR / "logs" / "quality"

DIMENSION_CLASSES = {
    "Q-GEN-01": "LIMITED REQUIREMENT-KEYWORD SCREEN — NOT SEMANTICALLY VALIDATED",
    "Q-RSN-01": "RULE-BASED FINAL-ANSWER CHECK (REQUIRES IDENTIFYING CAROL AS SHORTEST)",
    "Q-MTH-01": "LIMITED EXACT-ANSWER CHECK — NOT A GENERAL MATHEMATICAL EVALUATOR",
    "Q-COD-01": "LOCAL SUBPROCESS SYNTAX/ASSERT CHECK — NOT SANDBOX-VERIFIED",
    "Q-TOL-01": "STRUCTURED OUTPUT GENERATION TESTED — LIVE TOOL EXECUTION NOT TESTED",
    "Q-LNG-01": "SCRIPT/REPETITION SCREEN — SEMANTIC HINDI/HINGLISH NOT VALIDATED",
}


def main():
    v2 = json.loads(V2_PATH.read_text(encoding="utf-8"))
    out_models = []
    for m in v2["models"]:
        fname = m["file"]
        slug = fname.replace(".gguf", "").replace(" ", "_")
        prompts_v3 = []
        for p in m["prompts"]:
            pid = p["id"]
            v2_st = p["revised_status"]
            final_prev = p.get("final_answer_preview", "")
            lpath = LOG_DIR / f"{slug}_{pid}.log"
            raw_txt = lpath.read_text(encoding="utf-8", errors="replace") if lpath.exists() else ""
            unclosed_think = ("[Start thinking]" in raw_txt and "[End thinking]" not in raw_txt) or ("<think>" in raw_txt and "</think>" not in raw_txt)

            # Determine v3 status strictly from saved evidence without re-running code
            if v2_st == "LENGTH_CENSORED":
                v3_st = "UNCLOSED_THINKING_TRUNCATION" if unclosed_think else "VISIBLY_INCOMPLETE_OUTPUT"
            elif pid == "Q-COD-01" and v2_st == "PASS":
                v3_st = "LOCAL_SUBPROCESS_TEST_PASS — NOT SANDBOX-VERIFIED"
            elif pid == "Q-RSN-01" and v2_st == "PASS":
                low = final_prev.lower()
                if "carol" in low and ("shortest" in low or "shorter than" in low):
                    v3_st = "PASS"
                else:
                    v3_st = "FAIL_DOES_NOT_ESTABLISH_SHORTEST"
            else:
                v3_st = v2_st

            prompts_v3.append({
                "id": pid,
                "dimension_classification": DIMENSION_CLASSES[pid],
                "historical_heuristic_score": p["historical_heuristic_score"],
                "v2_status": v2_st,
                "v3_status": v3_st,
                "gen_tokens": "TOKEN_COUNT_UNAVAILABLE",
                "unclosed_thinking_observed": unclosed_think,
                "detail": p["detail"],
                "final_answer_preview": final_prev,
            })
        out_models.append({"file": fname, "prompts": prompts_v3})

    out = {
        "historical_v1_classification": "HEURISTIC_SCREENING — NOT A VALIDATED QUALITY RANKING",
        "v2_v3_classification": "LIMITED POST-LOG STRUCTURAL AND RULE-BASED EVALUATION — NOT A VALIDATED QUALITY BENCHMARK",
        "overall_ranking_computed": False,
        "token_count_note": "llama-cli b13024 logs record '[ Prompt: X t/s | Generation: Y t/s ]' without generated token counts; hence gen_tokens is TOKEN_COUNT_UNAVAILABLE.",
        "python_execution_note": "AUD-S3-021: Q-COD-01 checks in v2 ran in a normal local Windows subprocess without OS/filesystem/network/privilege isolation and were NOT re-executed in v3.",
        "models": out_models,
    }
    (REF_DIR / "stage3_quality_reevaluation_v3.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    for m in out_models:
        print(f"{m['file']} -> " + str({p['id']: p['v3_status'] for p in m['prompts']}))


if __name__ == "__main__":
    main()
