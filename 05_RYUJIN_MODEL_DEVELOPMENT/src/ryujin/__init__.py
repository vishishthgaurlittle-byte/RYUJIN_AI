"""RYUJIN original neural model package."""

from .config import RyujinConfig
from .transformer import RyujinForCausalLM

__all__ = ["RyujinConfig", "RyujinForCausalLM"]
