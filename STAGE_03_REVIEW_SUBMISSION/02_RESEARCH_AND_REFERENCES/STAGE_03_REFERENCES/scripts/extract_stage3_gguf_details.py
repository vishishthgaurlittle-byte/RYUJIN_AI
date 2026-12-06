import json
from pathlib import Path

meta_path = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_02_REFERENCES\gguf_forensic_metadata.json")
tensor_path = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\stage3_tensor_flags.json")

data = json.loads(meta_path.read_text(encoding="utf-8"))
tensor_flags_map = {}
if tensor_path.exists():
    for tr in json.loads(tensor_path.read_text(encoding="utf-8")):
        tensor_flags_map[tr["file"]] = tr.get("tensor_flags", {})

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
        "tensor_flags": tensor_flags_map.get(r["file"], {}),
    })

out_path = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\stage3_arch_kv_analysis.json")
out_path.write_text(json.dumps(out_rows, indent=2), encoding="utf-8")
for x in out_rows:
    tf = x.get("tensor_flags", {})
    print(f"{x['file']} | FP16@4K={x['kv_fp16_4k_mib']} MiB | Q8_0@4K={x['kv_q8_0_4k_mib']} MiB | tied={tf.get('tied_embeddings_inferred_from_absent_output_weight')} | gen_tool={x['is_generative_tool_capable_candidate']}")
