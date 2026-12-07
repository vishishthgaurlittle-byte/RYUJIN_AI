"""Milestone 1-3 controlled local prototype experiment (RYUJIN-Proto-v0.1)."""

import json
import sys
import time
from pathlib import Path
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ryujin.checkpoint import load_checkpoint, save_checkpoint
from ryujin.config import RyujinConfig
from ryujin.data import process_corpus
from ryujin.inference import generate_text
from ryujin.tokenizer import RyujinTokenizer
from ryujin.training import get_free_ram_mb, train_steps
from ryujin.transformer import RyujinForCausalLM


def main():
    t0 = time.perf_counter()
    free_before = get_free_ram_mb()
    proc_dir = ROOT / "04_DATA_ENGINEERING" / "processed_proto"
    manifest = process_corpus(ROOT / "04_DATA_ENGINEERING" / "ryujin_proto_corpus.jsonl", proc_dir)

    train_texts = [json.loads(l)["text"] for l in (proc_dir / "train.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    tok = RyujinTokenizer.train_from_texts(train_texts, vocab_size=1024)
    tok_path = ROOT / "03_TOKENIZER" / "ryujin_proto_tokenizer.json"
    tok.save(tok_path)

    cfg = RyujinConfig(
        model_name="RYUJIN-Proto-v0.1",
        vocab_size=tok.vocab_size,
        hidden_size=128,
        intermediate_size=384,
        num_hidden_layers=4,
        num_attention_heads=4,
        num_key_value_heads=2,
        max_position_embeddings=256,
        pad_token_id=tok.pad_id,
        bos_token_id=tok.bos_id,
        eos_token_id=tok.eos_id,
    )

    seqs = [tok.encode(t, add_bos=True, add_eos=True) for t in train_texts]
    max_len = max(len(s) for s in seqs)
    padded = [s + [tok.pad_id] * (max_len - len(s)) for s in seqs]
    batch = torch.tensor(padded, dtype=torch.long)

    model = RyujinForCausalLM(cfg)
    losses = train_steps(model, [batch], steps=40, lr=3e-3, seed=42)

    ckpt_dir = ROOT / "10_CHECKPOINTS" / "ryujin_proto_v0_1"
    ckpt_manifest = save_checkpoint(model, ckpt_dir, metadata={"steps": 40, "loss_start": losses[0], "loss_end": losses[-1]})

    # Reload independently and generate
    reloaded = load_checkpoint(ckpt_dir)
    sample_out = generate_text(reloaded, tok, "<|im_start|>user\nWho are you?<|im_end|>\n<|im_start|>assistant\n", max_new_tokens=24, temperature=0.0)
    free_after = get_free_ram_mb()

    res = {
        "experiment_id": "EXP-PROTO-001",
        "model_name": cfg.model_name,
        "unique_parameters": model.count_unique_parameters(),
        "vocab_size": tok.vocab_size,
        "dataset_manifest": manifest,
        "steps": 40,
        "loss_initial": round(losses[0], 4),
        "loss_final": round(losses[-1], 4),
        "checkpoint_manifest": ckpt_manifest,
        "sample_generation": sample_out,
        "free_ram_before_mb": round(free_before, 2),
        "free_ram_after_mb": round(free_after, 2),
        "elapsed_s": round(time.perf_counter() - t0, 2),
    }
    (ROOT / "11_EXPERIMENTS" / "experiment_m1_m3_results.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
