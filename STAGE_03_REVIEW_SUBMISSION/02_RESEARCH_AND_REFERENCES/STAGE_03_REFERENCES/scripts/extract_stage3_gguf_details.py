import json
from pathlib import Path

meta_path = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_02_REFERENCES\gguf_forensic_metadata.json")
tensor_path = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\stage3_tensor_flags.json")

data = json.loads(meta_path.read_text(encoding="utf-8"))
tensor_flags_map = {}
if tensor_path.exists():
    for tr in json.loads(tensor_path.read_text(encoding="utf-8")):
        tensor_flags_map[tr["file"]] = tr.get("tensor_flags", {})

UPSTREAM_CONFIG_EVIDENCE = {
    "qwen3-0.6b-q4_k_m.gguf": ("https://huggingface.co/Qwen/Qwen3-0.6B/raw/c1899de289a04d12100db370d81485cdf75e47ca/config.json", "c1899de289a04d12100db370d81485cdf75e47ca", "2025-07-26T03:46:27.000Z", True),
    "Qwen3-0.6B-tools-Q4_K_M.gguf": (None, None, None, None),
    "qwen2.5-1.5b-instruct-q4_k_m.gguf": ("https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/raw/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/config.json", "989aa7980e4cf806f80c7fef2b1adb7bc71aa306", "2024-09-25T12:32:50.000Z", True),
    "Qwen2.5-Coder-1.5B-Instruct-Q3_K_M.gguf": ("https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/raw/2e1fd397ee46e1388853d2af2c993145b0f1098a/config.json", "2e1fd397ee46e1388853d2af2c993145b0f1098a", "2025-01-12T02:05:01.000Z", True),
    "Qwen2.5-Math-1.5B-Instruct-Q4_K_M.gguf": ("https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct/raw/aafeb0fc6f22cbf0eaeed126eff8be45b0360a35/config.json", "aafeb0fc6f22cbf0eaeed126eff8be45b0360a35", "2024-09-23T06:07:25.000Z", True),
    "Qwen3-1.7B-Q3_K_M.gguf": ("https://huggingface.co/Qwen/Qwen3-1.7B/raw/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/config.json", "70d244cc86ccca08cf5af4e1e306ecf908b1ad5e", "2025-07-26T03:46:32.000Z", True),
    "Qwen3-1.7B-Q4_K_M.gguf": ("https://huggingface.co/Qwen/Qwen3-1.7B/raw/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/config.json", "70d244cc86ccca08cf5af4e1e306ecf908b1ad5e", "2025-07-26T03:46:32.000Z", True),
    "SmolLM2-1.7B-Instruct-Q4_K_M.gguf": ("https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct/raw/31b70e2e869a7173562077fd711b654946d38674/config.json", "31b70e2e869a7173562077fd711b654946d38674", "2025-04-21T20:51:14.000Z", True),
    "qwen2.5-coder-3b-instruct-q4_k_m (1).gguf": ("https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/raw/488639f1ff808d1d3d0ba301aef8c11461451ec5/config.json", "488639f1ff808d1d3d0ba301aef8c11461451ec5", "2025-01-12T02:04:23.000Z", True),
    "Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf": ("https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/raw/66285546d2b821cf421d4f5eb2576359d3770cd3/config.json", "66285546d2b821cf421d4f5eb2576359d3770cd3", "2025-04-06T16:23:42.000Z", True),
    "phi-4-mini-instruct-q4_k_m.gguf": ("https://huggingface.co/microsoft/Phi-4-mini-instruct/raw/cfbefacb99257ffa30c83adab238a50856ac3083/config.json", "cfbefacb99257ffa30c83adab238a50856ac3083", "2025-12-10T20:24:40.000Z", True),
    "Qwen3-4B-Q4_K_S.gguf": ("https://huggingface.co/Qwen/Qwen3-4B/raw/1cfa9a7208912126459214e8b04321603b3df60c/config.json", "1cfa9a7208912126459214e8b04321603b3df60c", "2025-07-26T03:46:39.000Z", True),
    "Qwen3-4B-Q4_K_M.gguf": ("https://huggingface.co/Qwen/Qwen3-4B/raw/1cfa9a7208912126459214e8b04321603b3df60c/config.json", "1cfa9a7208912126459214e8b04321603b3df60c", "2025-07-26T03:46:39.000Z", True),
    "Qwen3-ASR-0.6B-Q8_0.gguf": ("https://huggingface.co/Qwen/Qwen3-ASR-0.6B/raw/5eb144179a02acc5e5ba31e748d22b0cf3e303b0/config.json", "5eb144179a02acc5e5ba31e748d22b0cf3e303b0", "2026-01-30T03:00:21.000Z", None),
    "qwen3-embedding-0.6b-q8_0.gguf": ("https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/raw/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3/config.json", "97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3", "2026-04-20T02:45:58.000Z", True),
}

out_rows = []
for r in data:
    md = r.get("metadata", {})
    arch = md.get("general.architecture", "UNKNOWN")
    p = arch if arch != "UNKNOWN" else ""
    layers = md.get(f"{p}.block_count") if p else None
    emb = md.get(f"{p}.embedding_length") if p else None
    ah = md.get(f"{p}.attention.head_count") if p else None
    kvh = md.get(f"{p}.attention.head_count_kv") if p else None
    kl = md.get(f"{p}.attention.key_length") if p else None
    ctx = md.get(f"{p}.context_length") if p else None
    rope_base = md.get(f"{p}.rope.freq_base") if p else None
    rms_eps = md.get(f"{p}.attention.layer_norm_rms_epsilon") if p else None
    head_dim = kl if kl else (emb // ah if (emb and ah) else None)

    kv_fp16_per_tok = None
    kv_q8_per_tok_num = None
    if layers and kvh and head_dim:
        # FP16: 2 tensors (K, V) * layers * kv_heads * head_dim * 2 bytes
        kv_fp16_per_tok = 2 * layers * kvh * head_dim * 2
        # Q8_0: 34 bytes per 32-element block (32 int8 + 1 FP16 scale) = 34/32 = 1.0625 bytes/elem
        kv_q8_per_tok_exact = (2 * layers * kvh * head_dim * 34) / 32
        kv_q8_per_tok_num = kv_q8_per_tok_exact

    ct = md.get("tokenizer.chat_template", "")
    has_think = ("<think>" in ct) or ("enable_thinking" in ct)
    has_tools_tpl = ("<tool_call>" in ct) or ("tools" in ct)
    is_embedding = (r["file"] == "qwen3-embedding-0.6b-q8_0.gguf")
    is_multimodal = arch in ("qwen2vl", "qwen3vl", "clip")
    tf = tensor_flags_map.get(r["file"], {})
    cfg_url, cfg_sha, cfg_mod, cfg_tie = UPSTREAM_CONFIG_EVIDENCE.get(r["file"], (None, None, None, None))
    if arch in ("clip", "UNKNOWN") or not tf:
        tied_status = "unknown_or_unresolved"
    elif tf.get("has_output_weight") is True:
        tied_status = "separate_output_tensor_present"
    elif tf.get("has_output_weight") is False:
        tied_status = "tied_confirmed_by_official_config" if cfg_tie is True else "output_tensor_absent_tied_inferred"
    else:
        tied_status = "unknown_or_unresolved"

    out_rows.append({
        "file": r["file"],
        "size_bytes": r["size_bytes"],
        "arch": arch,
        "layers": layers,
        "emb": emb,
        "heads_q": ah,
        "heads_kv": kvh,
        "head_dim": head_dim,
        "kv_fp16_bytes_per_tok": kv_fp16_per_tok,
        "kv_q8_0_bytes_per_tok": kv_q8_per_tok_num,
        "kv_fp16_4k_mib": round((kv_fp16_per_tok * 4096) / (1024 * 1024), 2) if kv_fp16_per_tok else None,
        "kv_q8_0_4k_mib": round((kv_q8_per_tok_num * 4096) / (1024 * 1024), 2) if kv_q8_per_tok_num else None,
        "kv_fp16_32k_mib": round((kv_fp16_per_tok * 32768) / (1024 * 1024), 2) if kv_fp16_per_tok else None,
        "kv_q8_0_32k_mib": round((kv_q8_per_tok_num * 32768) / (1024 * 1024), 2) if kv_q8_per_tok_num else None,
        "kv_note": (
            "Theoretical single-pass encoder/forward KV only; not persistent autoregressive generation cache"
            if is_embedding else
            ("Decoder KV only; excludes vision/audio encoder, projector, and activation memory" if is_multimodal else "Theoretical decoder KV cache only; excludes runtime/activation overhead")
        ),
        "max_ctx": ctx,
        "rope_base": rope_base,
        "rms_eps": rms_eps,
        "bos_id": md.get("tokenizer.ggml.bos_token_id"),
        "eos_id": md.get("tokenizer.ggml.eos_token_id"),
        "pad_id": md.get("tokenizer.ggml.padding_token_id"),
        "chat_template_has_think": has_think,
        "chat_template_has_tools_string": has_tools_tpl,
        "is_generative_tool_capable_candidate": (has_tools_tpl and not is_embedding),
        "tied_embedding_evidence_status": tied_status,
        "upstream_config_url": cfg_url,
        "upstream_config_revision": cfg_sha,
        "upstream_config_last_modified": cfg_mod,
        "upstream_tie_word_embeddings": cfg_tie,
        "tensor_flags": tf,
    })

out_path = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\stage3_arch_kv_analysis.json")
out_path.write_text(json.dumps(out_rows, indent=2), encoding="utf-8")
for x in out_rows:
    print(f"{x['file']} | status={x['tied_embedding_evidence_status']} | cfg_tie={x['upstream_tie_word_embeddings']} | gen_tool={x['is_generative_tool_capable_candidate']}")
