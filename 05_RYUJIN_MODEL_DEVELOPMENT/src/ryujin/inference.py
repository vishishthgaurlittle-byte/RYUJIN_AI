"""Standalone autoregressive inference for RYUJIN (no teacher dependencies)."""

import torch
import torch.nn.functional as F

from .tokenizer import RyujinTokenizer
from .transformer import RyujinForCausalLM


@torch.no_grad()
def generate_text(
    model: RyujinForCausalLM,
    tokenizer: RyujinTokenizer,
    prompt: str,
    max_new_tokens: int = 32,
    temperature: float = 0.0,
) -> str:
    """Autoregressively generate text from an independent RYUJIN checkpoint."""
    model.eval()
    ids = tokenizer.encode(prompt, add_bos=True, add_eos=False)
    x = torch.tensor([ids], dtype=torch.long)

    out = model(x)
    kv = out["past_key_values"]
    next_logits = out["logits"][:, -1, :]
    generated: list[int] = []

    for _ in range(max_new_tokens):
        if temperature <= 0.0:
            next_id = int(torch.argmax(next_logits, dim=-1).item())
        else:
            probs = F.softmax(next_logits / temperature, dim=-1)
            next_id = int(torch.multinomial(probs, num_samples=1).item())
        if next_id == tokenizer.eos_id:
            break
        generated.append(next_id)
        step_x = torch.tensor([[next_id]], dtype=torch.long)
        out = model(step_x, past_key_values=kv)
        kv = out["past_key_values"]
        next_logits = out["logits"][:, -1, :]

    return tokenizer.decode(generated, skip_special_tokens=True)
