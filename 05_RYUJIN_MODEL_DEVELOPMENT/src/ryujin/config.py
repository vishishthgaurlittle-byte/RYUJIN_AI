"""Model configuration and parameter/memory estimators for RYUJIN."""

from dataclasses import asdict, dataclass
import json
from pathlib import Path


@dataclass
class RyujinConfig:
    """Configuration for RYUJIN causal Transformer (scales from Proto to 1.6B)."""

    model_name: str = "RYUJIN-Proto"
    vocab_size: int = 2048
    hidden_size: int = 256
    intermediate_size: int = 704
    num_hidden_layers: int = 6
    num_attention_heads: int = 8
    num_key_value_heads: int = 2
    max_position_embeddings: int = 512
    rope_theta: float = 1_000_000.0
    rms_norm_eps: float = 1e-6
    tie_word_embeddings: bool = True
    use_qk_norm: bool = True
    pad_token_id: int = 0
    bos_token_id: int = 1
    eos_token_id: int = 2

    @property
    def head_dim(self) -> int:
        return self.hidden_size // self.num_attention_heads

    def estimate_parameters(self) -> dict[str, int]:
        """Return exact analytical parameter counts by component."""
        h = self.hidden_size
        i = self.intermediate_size
        l = self.num_hidden_layers
        kv_dim = self.num_key_value_heads * self.head_dim

        emb = self.vocab_size * h
        q_proj = h * h
        k_proj = h * kv_dim
        v_proj = h * kv_dim
        o_proj = h * h
        qk_norm = (2 * self.head_dim) if self.use_qk_norm else 0
        attn_per_layer = q_proj + k_proj + v_proj + o_proj + qk_norm
        ffn_per_layer = 3 * h * i  # SwiGLU gate, up, down
        norms_per_layer = 2 * h
        per_layer = attn_per_layer + ffn_per_layer + norms_per_layer
        out_head = 0 if self.tie_word_embeddings else emb
        total = emb + l * per_layer + h + out_head
        return {
            "embedding": emb,
            "attention_total": l * attn_per_layer,
            "ffn_total": l * ffn_per_layer,
            "norms_total": l * norms_per_layer + h + (l * qk_norm),
            "output_head": out_head,
            "total": total,
        }

    def estimate_q8_kv_mib(self, context_len: int = 4096) -> float:
        """Exact Q8_0 (34/32 bytes/elem) KV-cache footprint in MiB."""
        elems_per_tok = 2 * self.num_hidden_layers * self.num_key_value_heads * self.head_dim
        bytes_total = elems_per_tok * (34.0 / 32.0) * context_len
        return round(bytes_total / (1024 * 1024), 2)

    def save_json(self, path: Path) -> None:
        path.write_text(json.dumps(asdict(self), indent=2), encoding="utf-8")

    @classmethod
    def load_json(cls, path: Path) -> "RyujinConfig":
        return cls(**json.loads(path.read_text(encoding="utf-8")))

    @classmethod
    def target_core_1_6b(cls, vocab_size: int = 151936) -> "RyujinConfig":
        """Target RYUJIN-Core-1.6B-v1 blueprint configuration."""
        return cls(
            model_name="RYUJIN-Core-1.6B-v1",
            vocab_size=vocab_size,
            hidden_size=1536,
            intermediate_size=8960,
            num_hidden_layers=28,
            num_attention_heads=12,
            num_key_value_heads=2,
            max_position_embeddings=8192,
            rope_theta=1_000_000.0,
            rms_norm_eps=1e-6,
            tie_word_embeddings=True,
            use_qk_norm=True,
        )
