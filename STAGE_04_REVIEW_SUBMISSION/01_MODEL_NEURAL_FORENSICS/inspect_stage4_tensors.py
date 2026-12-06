import json
import struct
from collections import Counter
from pathlib import Path

MODELS_DIR = Path(r"A:\MASTER AI\Models")
OUT_PATH = Path(r"A:\MASTER AI\RYUJIN_AI\04_MODEL_CREATION_RESEARCH\01_MODEL_NEURAL_FORENSICS\stage4_tensor_forensics.json")
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

GGUF_TYPES = {
    0: 1, 1: 1, 2: 2, 3: 2, 4: 4, 5: 4, 6: 4, 7: 1, 8: 0, 9: 0, 10: 8, 11: 8, 12: 8
}
GGML_TYPE_NAMES = {
    0: "F32", 1: "F16", 2: "Q4_0", 3: "Q4_1", 6: "Q5_0", 7: "Q5_1",
    8: "Q8_0", 9: "Q8_1", 10: "Q2_K", 11: "Q3_K", 12: "Q4_K", 13: "Q5_K",
    14: "Q6_K", 15: "Q8_K", 16: "IQ2_XXS", 17: "IQ2_XS", 18: "IQ3_XXS",
    19: "IQ1_S", 20: "IQ4_NL", 21: "IQ3_S", 22: "IQ2_S", 23: "IQ4_XS",
    24: "I8", 25: "I16", 26: "I32", 27: "I64", 28: "F64", 29: "IQ1_M", 30: "BF16",
}


def read_str(f):
    n = struct.unpack("<Q", f.read(8))[0]
    return f.read(n).decode("utf-8", errors="replace")


def skip_val(f, vtype):
    if vtype == 8:
        n = struct.unpack("<Q", f.read(8))[0]
        f.seek(n, 1)
    elif vtype == 9:
        etype = struct.unpack("<I", f.read(4))[0]
        cnt = struct.unpack("<Q", f.read(8))[0]
        for _ in range(cnt):
            skip_val(f, etype)
    else:
        f.seek(GGUF_TYPES[vtype], 1)


def read_scalar_or_short(f, vtype, key):
    if vtype == 8:
        n = struct.unpack("<Q", f.read(8))[0]
        if n <= 256:
            return f.read(n).decode("utf-8", errors="replace")
        f.seek(n, 1)
        return f"<str:{n}chars>"
    if vtype == 9:
        etype = struct.unpack("<I", f.read(4))[0]
        cnt = struct.unpack("<Q", f.read(8))[0]
        for _ in range(cnt):
            skip_val(f, etype)
        return f"<array:{cnt}>"
    fmt = {0: "<B", 1: "<b", 2: "<H", 3: "<h", 4: "<I", 5: "<i", 6: "<f", 7: "<?", 10: "<Q", 11: "<q", 12: "<d"}[vtype]
    return struct.unpack(fmt, f.read(struct.calcsize(fmt)))[0]


def inspect_gguf(path: Path):
    with path.open("rb") as f:
        magic = f.read(4)
        if magic != b"GGUF":
            return {"file": path.name, "error": f"bad magic {magic!r}"}
        ver, n_tensors, n_kv = struct.unpack("<IQQ", f.read(20))
        md = {}
        for _ in range(n_kv):
            k = read_str(f)
            vt = struct.unpack("<I", f.read(4))[0]
            val = read_scalar_or_short(f, vt, k)
            if not k.startswith("tokenizer.ggml.tokens") and not k.startswith("tokenizer.ggml.merges") and not k.startswith("tokenizer.ggml.scores") and not k.startswith("tokenizer.ggml.token_type"):
                md[k] = val

        tensors = []
        type_counts = Counter()
        total_params = 0
        for _ in range(n_tensors):
            tname = read_str(f)
            ndims = struct.unpack("<I", f.read(4))[0]
            dims = list(struct.unpack(f"<{ndims}Q", f.read(8 * ndims)))
            ttype, offset = struct.unpack("<IQ", f.read(12))
            tname_type = GGML_TYPE_NAMES.get(ttype, f"TYPE_{ttype}")
            n_elem = 1
            for d in dims:
                n_elem *= d
            total_params += n_elem
            type_counts[tname_type] += 1
            tensors.append({"name": tname, "dims": dims, "type": tname_type, "offset": offset, "params": n_elem})

    # Summarize layer-0 and non-blk tensors for compact structural map
    sample_non_blk = [t for t in tensors if not t["name"].startswith("blk.")]
    sample_blk0 = [t for t in tensors if t["name"].startswith("blk.0.")]
    return {
        "file": path.name,
        "size_bytes": path.stat().st_size,
        "gguf_version": ver,
        "tensor_count": n_tensors,
        "total_tensor_elements": total_params,
        "tensor_type_distribution": dict(type_counts),
        "arch": md.get("general.architecture", "UNKNOWN"),
        "general_name": md.get("general.name"),
        "quantization_version": md.get("general.quantization_version"),
        "file_type": md.get("general.file_type"),
        "non_block_tensors": sample_non_blk,
        "block_0_tensors": sample_blk0,
    }


def main():
    rows = []
    for p in sorted(MODELS_DIR.glob("*.gguf"), key=lambda x: x.name.lower()):
        rows.append(inspect_gguf(p))
    OUT_PATH.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    for r in rows:
        print(f"{r['file']} | arch={r['arch']} | tensors={r['tensor_count']} | elems={r['total_tensor_elements']:,} | types={r['tensor_type_distribution']}")


if __name__ == "__main__":
    main()
