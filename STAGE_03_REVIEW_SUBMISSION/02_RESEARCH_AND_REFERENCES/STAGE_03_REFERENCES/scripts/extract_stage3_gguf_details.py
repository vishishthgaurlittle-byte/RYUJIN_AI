import json
from pathlib import Path

data = json.load(
    open(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_02_REFERENCES\gguf_forensic_metadata.json", encoding="utf-8")
)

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
    vl = md.get(f"{p}.attention.value_length") if p else None
    ctx = md.get(f"{p}.context_length") if p else None
    rope_base = md.get(f"{p}.rope.freq_base") if p else None
    rms_eps = md.get(f"{p}.attention.layer_norm_rms_epsilon") if p else None
    head_dim = kl if kl else (emb // ah if (emb and ah) else None)

    kv_fp16_per_tok = None
    kv_q8_per_tok = None
    if layers and kvh and head_dim:
        # 2 tensors (K and V) * layers * kv_heads * head_dim * bytes_per_element
        kv_fp16_per_tok = 2 * layers * kvh * head_dim * 2
        kv_q8_per_tok = 2 * layers * kvh * head_dim * 1

    ct = md.get("tokenizer.chat_template", "")
    has_think = ("<think>" in ct) or ("enable_thinking" in ct)
    has_tools = ("<tool_call>" in ct) or ("tools" in ct)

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
        "kv_q8_bytes_per_tok": kv_q8_per_tok,
        "kv_fp16_4k_mib": round((kv_fp16_per_tok * 4096) / (1024 * 1024), 2) if kv_fp16_per_tok else None,
        "kv_fp16_32k_mib": round((kv_fp16_per_tok * 32768) / (1024 * 1024), 2) if kv_fp16_per_tok else None,
        "max_ctx": ctx,
        "rope_base": rope_base,
        "rms_eps": rms_eps,
        "bos_id": md.get("tokenizer.ggml.bos_token_id"),
        "eos_id": md.get("tokenizer.ggml.eos_token_id"),
        "pad_id": md.get("tokenizer.ggml.padding_token_id"),
        "chat_template_has_think": has_think,
        "chat_template_has_tools": has_tools,
    })

out_path = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES\stage3_arch_kv_analysis.json")
out_path.write_text(json.dumps(out_rows, indent=2), encoding="utf-8")
for x in out_rows:
    print(f"{x['file']} | hdim={x['head_dim']} | kv/tok(FP16)={x['kv_fp16_bytes_per_tok']}B | 4K={x['kv_fp16_4k_mib']}MiB | 32K={x['kv_fp16_32k_mib']}MiB | think={x['chat_template_has_think']} | tools={x['chat_template_has_tools']}")
