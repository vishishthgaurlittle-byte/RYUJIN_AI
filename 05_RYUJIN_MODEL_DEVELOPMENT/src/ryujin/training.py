"""Controlled local training loop with Windows RAM safety guard."""

import ctypes
from ctypes import wintypes
import math
import torch

from .transformer import RyujinForCausalLM


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [
        ("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD),
        ("ullTotalPhys", ctypes.c_uint64), ("ullAvailPhys", ctypes.c_uint64),
        ("ullTotalPageFile", ctypes.c_uint64), ("ullAvailPageFile", ctypes.c_uint64),
        ("ullTotalVirtual", ctypes.c_uint64), ("ullAvailVirtual", ctypes.c_uint64),
        ("ullAvailExtendedVirtual", ctypes.c_uint64),
    ]


def get_free_ram_mb() -> float:
    st = MEMORYSTATUSEX()
    st.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    ctypes.WinDLL("kernel32", use_last_error=True).GlobalMemoryStatusEx(ctypes.byref(st))
    return st.ullAvailPhys / (1024 * 1024)


def train_steps(
    model: RyujinForCausalLM,
    batches: list[torch.Tensor],
    steps: int = 30,
    lr: float = 1e-3,
    seed: int = 42,
    safety_floor_mb: float = 2000.0,
) -> list[float]:
    """Run controlled AdamW training steps and return per-step loss history."""
    torch.manual_seed(seed)
    model.train()
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01)
    losses: list[float] = []

    for step in range(steps):
        if get_free_ram_mb() < safety_floor_mb:
            raise MemoryError(f"Free RAM dropped below {safety_floor_mb} MB floor at step {step}")
        batch = batches[step % len(batches)]
        # Cosine schedule with 10% warmup
        warmup = max(1, steps // 10)
        if step < warmup:
            scale = (step + 1) / warmup
        else:
            progress = (step - warmup) / max(1, steps - warmup)
            scale = 0.1 + 0.9 * 0.5 * (1.0 + math.cos(math.pi * progress))
        for g in opt.param_groups:
            g["lr"] = lr * scale

        opt.zero_grad(set_to_none=True)
        out = model(batch, labels=batch)
        loss = out["loss"]
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        losses.append(float(loss.item()))
    return losses
