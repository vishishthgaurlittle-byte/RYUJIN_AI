"""Automated unit and integration tests for RYUJIN neural prototype."""

import sys
from pathlib import Path
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ryujin.checkpoint import load_checkpoint, save_checkpoint
from ryujin.config import RyujinConfig
from ryujin.data import process_corpus
from ryujin.inference import generate_text
from ryujin.tokenizer import RyujinTokenizer
from ryujin.training import train_steps
from ryujin.transformer import RyujinForCausalLM


def test_config_estimators():
    cfg_1_6b = RyujinConfig.target_core_1_6b(vocab_size=151936)
    assert cfg_1_6b.estimate_q8_kv_mib(4096) == 59.5
    p_est = cfg_1_6b.estimate_parameters()["total"]
    assert 1_500_000_000 < p_est < 1_600_000_000

    small = RyujinConfig(vocab_size=256, hidden_size=64, intermediate_size=192, num_hidden_layers=2, num_attention_heads=4, num_key_value_heads=2, max_position_embeddings=64)
    model = RyujinForCausalLM(small)
    assert model.count_unique_parameters() == small.estimate_parameters()["total"]


def test_forward_kv_cache_equivalence():
    cfg = RyujinConfig(vocab_size=128, hidden_size=64, intermediate_size=128, num_hidden_layers=2, num_attention_heads=4, num_key_value_heads=2, max_position_embeddings=64)
    model = RyujinForCausalLM(cfg)
    model.eval()
    ids = torch.tensor([[1, 5, 12, 7, 9]], dtype=torch.long)
    full_logits = model(ids)["logits"][:, -1, :]

    prefill = model(ids[:, :-1])
    step = model(ids[:, -1:], past_key_values=prefill["past_key_values"])
    step_logits = step["logits"][:, -1, :]
    assert torch.allclose(full_logits, step_logits, atol=1e-5)


def test_tokenizer_multilingual_roundtrip(tmp_path):
    texts = [
        "Hello RYUJIN, check KV cache.",
        "नमस्ते RYUJIN, हिंदी देवनागरी परीक्षण।",
        "Bhai Hinglish aur def foo(): return 42",
    ]
    tok = RyujinTokenizer.train_from_texts(texts, vocab_size=512)
    tok_path = tmp_path / "tok.json"
    tok.save(tok_path)
    tok2 = RyujinTokenizer.load(tok_path)
    for t in texts:
        ids = tok2.encode(t)
        assert tok2.decode(ids) == t


def test_data_pipeline_filters_pii_and_duplicates(tmp_path):
    corpus = Path(__file__).resolve().parents[1] / "04_DATA_ENGINEERING" / "ryujin_proto_corpus.jsonl"
    manifest = process_corpus(corpus, tmp_path / "processed")
    assert manifest["rejected"]["pii_secret"] == 1
    assert manifest["rejected"]["duplicate"] == 1
    assert manifest["train_count"] + manifest["val_count"] == 10


def test_training_checkpoint_and_inference(tmp_path):
    cfg = RyujinConfig(vocab_size=512, hidden_size=64, intermediate_size=192, num_hidden_layers=2, num_attention_heads=4, num_key_value_heads=2, max_position_embeddings=64)
    texts = ["RYUJIN local neural core initialized cleanly." for _ in range(4)]
    tok = RyujinTokenizer.train_from_texts(texts, vocab_size=512)
    ids = tok.encode(texts[0], add_bos=True, add_eos=True)
    batch = torch.tensor([ids, ids], dtype=torch.long)

    model = RyujinForCausalLM(cfg)
    losses = train_steps(model, [batch], steps=15, lr=5e-3, seed=42)
    assert losses[-1] < losses[0]

    ckpt_dir = tmp_path / "ckpt"
    save_checkpoint(model, ckpt_dir, metadata={"final_loss": losses[-1]})
    reloaded = load_checkpoint(ckpt_dir)
    for p1, p2 in zip(model.parameters(), reloaded.parameters()):
        assert torch.equal(p1, p2)

    gen = generate_text(reloaded, tok, "RYUJIN", max_new_tokens=10, temperature=0.0)
    assert isinstance(gen, str) and len(gen) > 0
