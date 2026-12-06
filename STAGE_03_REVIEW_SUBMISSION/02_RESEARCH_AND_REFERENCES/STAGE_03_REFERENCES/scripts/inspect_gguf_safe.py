#!/usr/bin/env python3
"""
inspect_gguf_safe.py — Safe, read-only GGUF v3 header & tensor-name inspector.

Unlike the historical Stage 2 script (inspect_gguf.py), this script:
  1. Accepts explicit --input-dir and --output CLI arguments.
  2. Refuses to overwrite accepted Stage 2 evidence by default.
  3. Never modifies any .gguf model file.
  4. Scans ALL tensor names in the header to verify presence of output.weight
     (for tied-embedding verification) and multimodal/architecture tensors.
"""
import argparse
import json
import struct
import sys
from pathlib import Path

GGUF_TYPES = {
    0: "UINT8", 1: "INT8", 2: "UINT16", 3: "INT16",
    4: "UINT32", 5: "INT32", 6: "FLOAT32", 7: "BOOL",
    8: "STRING", 9: "ARRAY", 10: "UINT64", 11: "INT64", 12: "FLOAT64",
}

GGML_TYPES = {
    0: "F32", 1: "F16", 2: "Q4_0", 3: "Q4_1", 6: "Q5_0", 7: "Q5_1",
    8: "Q8_0", 9: "Q8_1", 10: "Q2_K", 11: "Q3_K", 12: "Q4_K", 13: "Q5_K",
    14: "Q6_K", 15: "Q8_K", 16: "IQ2_XXS", 17: "IQ2_XS", 18: "IQ3_XXS",
    19: "IQ1_S", 20: "IQ4_NL", 21: "IQ3_S", 22: "IQ2_S", 23: "IQ4_XS",
    24: "I8", 25: "I16", 26: "I32", 27: "I64", 28: "F64", 29: "IQ1_M", 30: "BF16",
}


def read_str(f):
    n = struct.unpack("<Q", f.read(8))[0]
    if n > 10_000_000:
        raise ValueError(f"String too long: {n}")
    return f.read(n).decode("utf-8", errors="replace")


def read_val(f, vtype, capture=True):
    if vtype == 0:
        return struct.unpack("<B", f.read(1))[0]
    if vtype == 1:
        return struct.unpack("<b", f.read(1))[0]
    if vtype == 2:
        return struct.unpack("<H", f.read(2))[0]
    if vtype == 3:
        return struct.unpack("<h", f.read(2))[0]
    if vtype == 4:
        return struct.unpack("<I", f.read(4))[0]
    if vtype == 5:
        return struct.unpack("<i", f.read(4))[0]
    if vtype == 6:
        return struct.unpack("<f", f.read(4))[0]
    if vtype == 7:
        return bool(struct.unpack("<B", f.read(1))[0])
    if vtype == 8:
        n = struct.unpack("<Q", f.read(8))[0]
        if n > 10_000_000:
            raise ValueError(f"Str len {n}")
        if not capture and n > 2048:
            f.seek(n, 1)
            return f"<string len={n}>"
        s = f.read(n).decode("utf-8", errors="replace")
        return s if len(s) <= 500 else s[:500] + f"... <truncated total_len={len(s)}>"
    if vtype == 9:
        elem_type, count = struct.unpack("<IQ", f.read(12))
        if elem_type in (0, 1, 7):
            elem_sz = 1
        elif elem_type in (2, 3):
            elem_sz = 2
        elif elem_type in (4, 5, 6):
            elem_sz = 4
        elif elem_type in (10, 11, 12):
            elem_sz = 8
        else:
            elem_sz = None
        if elem_sz is not None and count > 32:
            f.seek(elem_sz * count, 1)
            return f"<array[{count}] of {GGUF_TYPES.get(elem_type, elem_type)}>"
        if elem_type == 8 and count > 32:
            for _ in range(count):
                ln = struct.unpack("<Q", f.read(8))[0]
                f.seek(ln, 1)
            return f"<array[{count}] of STRING>"
        return [read_val(f, elem_type, capture=True) for _ in range(count)]
    if vtype == 10:
        return struct.unpack("<Q", f.read(8))[0]
    if vtype == 11:
        return struct.unpack("<q", f.read(8))[0]
    if vtype == 12:
        return struct.unpack("<d", f.read(8))[0]
    raise ValueError(f"Unknown vtype {vtype}")


def inspect_gguf(path: Path):
    info = {"file": path.name, "size_bytes": path.stat().st_size}
    with path.open("rb") as f:
        magic = f.read(4)
        if magic != b"GGUF":
            info["error"] = f"Invalid magic: {magic!r}"
            return info
        version, tensor_count, kv_count = struct.unpack("<IQQ", f.read(20))
        info["gguf_version"] = version
        info["tensor_count"] = tensor_count
        info["kv_count"] = kv_count
        kv = {}
        for _ in range(kv_count):
            k = read_str(f)
            vt = struct.unpack("<I", f.read(4))[0]
            skip_large = (
                k.startswith("tokenizer.ggml.tokens")
                or k.startswith("tokenizer.ggml.merges")
                or k.startswith("tokenizer.ggml.scores")
                or k.startswith("tokenizer.ggml.token_type")
            )
            kv[k] = read_val(f, vt, capture=(not skip_large))
        info["metadata"] = kv
        ttype_counts = {}
        has_output_weight = False
        has_token_embd = False
        has_q_norm = False
        has_k_norm = False
        for _idx in range(tensor_count):
            tname = read_str(f)
            ndims = struct.unpack("<I", f.read(4))[0]
            _dims = struct.unpack(f"<{ndims}Q", f.read(8 * ndims))
            ttype, _offset = struct.unpack("<IQ", f.read(12))
            tname_type = GGML_TYPES.get(ttype, str(ttype))
            ttype_counts[tname_type] = ttype_counts.get(tname_type, 0) + 1
            if tname == "output.weight":
                has_output_weight = True
            if tname == "token_embd.weight":
                has_token_embd = True
            if "attn_q_norm" in tname:
                has_q_norm = True
            if "attn_k_norm" in tname:
                has_k_norm = True
        info["tensor_type_counts"] = ttype_counts
        info["tensor_flags"] = {
            "has_token_embd_weight": has_token_embd,
            "has_output_weight": has_output_weight,
            "tied_embeddings_inferred_from_absent_output_weight": (has_token_embd and not has_output_weight),
            "has_attn_q_norm": has_q_norm,
            "has_attn_k_norm": has_k_norm,
        }
    return info


def main():
    parser = argparse.ArgumentParser(description="Safe read-only GGUF header & tensor inspector.")
    parser.add_argument("--input-dir", required=True, type=Path, help="Directory containing .gguf files")
    parser.add_argument("--output", required=True, type=Path, help="Explicit output JSON path")
    parser.add_argument("--overwrite", action="store_true", help="Allow overwriting --output if it exists")
    args = parser.parse_args()

    resolved_out = args.output.resolve()
    if "STAGE_02_REFERENCES" in str(resolved_out):
        print("ERROR: Refusing to write into protected STAGE_02_REFERENCES.", file=sys.stderr)
        sys.exit(2)
    if resolved_out.exists() and not args.overwrite:
        print(f"ERROR: Output exists ({resolved_out}); pass --overwrite to replace.", file=sys.stderr)
        sys.exit(1)

    results = []
    for p in sorted(args.input_dir.iterdir()):
        if p.is_file() and p.suffix.lower() == ".gguf":
            try:
                results.append(inspect_gguf(p))
            except Exception as e:
                results.append({"file": p.name, "size_bytes": p.stat().st_size, "error": str(e)})

    resolved_out.parent.mkdir(parents=True, exist_ok=True)
    resolved_out.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"PARSED_COUNT: {len(results)} -> {resolved_out}")
    for r in results:
        tf = r.get("tensor_flags", {})
        print(f"{r['file']} | output.weight={tf.get('has_output_weight')} | tied={tf.get('tied_embeddings_inferred_from_absent_output_weight')} | qk_norm={tf.get('has_attn_q_norm') and tf.get('has_attn_k_norm')}")


if __name__ == "__main__":
    main()
