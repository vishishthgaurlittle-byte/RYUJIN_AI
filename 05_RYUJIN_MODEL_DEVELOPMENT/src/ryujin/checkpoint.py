"""Safetensors checkpoint save/load and SHA-256 verification for RYUJIN."""

import hashlib
import json
from pathlib import Path
import torch
from safetensors.torch import load_file, save_file

from .config import RyujinConfig
from .transformer import RyujinForCausalLM


def save_checkpoint(model: RyujinForCausalLM, out_dir: Path, metadata: dict[str, object] | None = None) -> dict[str, object]:
    out_dir.mkdir(parents=True, exist_ok=True)
    model.config.save_json(out_dir / "config.json")

    state = model.state_dict()
    # safetensors requires non-shared tensor storage when saving tied weights
    if model.config.tie_word_embeddings and "lm_head.weight" in state:
        state = {k: v for k, v in state.items() if k != "lm_head.weight"}

    weights_path = out_dir / "model.safetensors"
    save_file(state, str(weights_path))
    weights_sha = hashlib.sha256(weights_path.read_bytes()).hexdigest().upper()

    manifest = {
        "model_name": model.config.model_name,
        "unique_parameters": model.count_unique_parameters(),
        "weights_file": "model.safetensors",
        "weights_size_bytes": weights_path.stat().st_size,
        "weights_sha256": weights_sha,
        "metadata": metadata or {},
    }
    (out_dir / "checkpoint_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def load_checkpoint(ckpt_dir: Path, device: str = "cpu") -> RyujinForCausalLM:
    cfg = RyujinConfig.load_json(ckpt_dir / "config.json")
    model = RyujinForCausalLM(cfg).to(device)
    state = load_file(str(ckpt_dir / "model.safetensors"), device=device)
    if cfg.tie_word_embeddings and "lm_head.weight" not in state:
        state["lm_head.weight"] = state["embed_tokens.weight"]
    model.load_state_dict(state, strict=True)
    return model
