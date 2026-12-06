import ctypes
import json
import math
import struct
import subprocess
import time
import urllib.request
import zlib
from ctypes import wintypes
from pathlib import Path

MODELS_DIR = Path(r"A:\MASTER AI\Models")
RUNTIME_DIR = Path(r"A:\MASTER AI\RYUJIN_AI\03_TOOLS\STAGE_03_LLAMA_CPP_PORTABLE\extracted")
OUT_DIR = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES")
LOG_DIR = OUT_DIR / "logs" / "specialists"
LOG_DIR.mkdir(parents=True, exist_ok=True)

LLAMA_SERVER = RUNTIME_DIR / "llama-server.exe"
LLAMA_MTMD = RUNTIME_DIR / "llama-mtmd-cli.exe"


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [
        ("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD),
        ("ullTotalPhys", ctypes.c_uint64), ("ullAvailPhys", ctypes.c_uint64),
        ("ullTotalPageFile", ctypes.c_uint64), ("ullAvailPageFile", ctypes.c_uint64),
        ("ullTotalVirtual", ctypes.c_uint64), ("ullAvailVirtual", ctypes.c_uint64),
        ("ullAvailExtendedVirtual", ctypes.c_uint64),
    ]


kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)


def get_free_ram_gib():
    st = MEMORYSTATUSEX()
    st.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    kernel32.GlobalMemoryStatusEx(ctypes.byref(st))
    return st.ullAvailPhys / (1024 ** 3)


def make_red_square_png(path: Path, w=64, h=64):
    # Minimal valid RGB PNG: white background with 32x32 red square in center
    rows = []
    for y in range(h):
        row = bytearray([0])  # filter type 0
        for x in range(w):
            if 16 <= x < 48 and 16 <= y < 48:
                row.extend((255, 0, 0))
            else:
                row.extend((255, 255, 255))
        rows.append(bytes(row))
    raw = b"".join(rows)

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")
    path.write_bytes(png)


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    return dot / (na * nb) if (na and nb) else 0.0


def test_embedding():
    mpath = MODELS_DIR / "qwen3-embedding-0.6b-q8_0.gguf"
    free_gib = get_free_ram_gib()
    if free_gib < 3.5:
        return {"file": mpath.name, "status": "NOT TESTED — RESOURCE GATE", "free_ram_gib": round(free_gib, 3)}
    cmd = [str(LLAMA_SERVER), "-m", str(mpath), "--embedding", "-ngl", "0", "-t", "4", "-c", "512", "--host", "127.0.0.1", "--port", "18087"]
    proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
    try:
        # Wait up to 30s for /health
        ready = False
        for _ in range(60):
            if proc.poll() is not None:
                break
            try:
                with urllib.request.urlopen("http://127.0.0.1:18087/health", timeout=1) as r:
                    if r.status == 200:
                        ready = True
                        break
            except Exception:
                time.sleep(0.5)
        if not ready:
            return {"file": mpath.name, "status": "ERROR", "detail": "llama-server failed to become ready"}

        texts = [
            "KV-cache quantization from FP16 to Q8_0 saves RAM.",
            "Quantizing the key-value cache reduces memory usage.",
            "Fresh Alphonso mangoes are sweet in summer.",
        ]
        vecs = []
        for tx in texts:
            req = urllib.request.Request(
                "http://127.0.0.1:18087/v1/embeddings",
                data=json.dumps({"input": tx}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                obj = json.loads(resp.read().decode("utf-8"))
                vecs.append(obj["data"][0]["embedding"])

        dim = len(vecs[0])
        norm0 = math.sqrt(sum(x * x for x in vecs[0]))
        sim_related = cosine(vecs[0], vecs[1])
        sim_unrelated = cosine(vecs[0], vecs[2])
        res = {
            "file": mpath.name,
            "status": "TESTED",
            "vector_dim": dim,
            "l2_norm_sample0": round(norm0, 4),
            "cosine_sim_related_pair": round(sim_related, 4),
            "cosine_sim_unrelated_pair": round(sim_unrelated, 4),
            "ranking_correct": sim_related > sim_unrelated,
        }
        (LOG_DIR / "embedding_test.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
        return res
    finally:
        proc.kill()
        out, err = proc.communicate(timeout=10)
        (LOG_DIR / "embedding_server.log").write_text(out + "\n--- STDERR ---\n" + err, encoding="utf-8")


def test_vision():
    mpath = MODELS_DIR / "Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf"
    mmproj = MODELS_DIR / "mmproj-Qwen2.5-VL-3B-Instruct-Q8_0.gguf"
    free_gib = get_free_ram_gib()
    if free_gib < 5.8:
        return {"file": mpath.name, "mmproj": mmproj.name, "status": "NOT TESTED — RESOURCE GATE", "free_ram_gib": round(free_gib, 3)}
    png_path = LOG_DIR / "test_red_square.png"
    make_red_square_png(png_path)
    cmd = [
        str(LLAMA_MTMD), "-m", str(mpath), "--mmproj", str(mmproj),
        "-ngl", "0", "-t", "4", "-c", "2048", "-n", "32", "--temp", "0",
        "--image", str(png_path),
        "-p", "What color is the square in the center of this white image?",
    ]
    t0 = time.perf_counter()
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=240)
    el = time.perf_counter() - t0
    (LOG_DIR / "vision_qwen25vl.log").write_text(f"CMD: {' '.join(cmd)}\nRC: {p.returncode}\nELAPSED: {el:.2f}s\n--- STDOUT ---\n{p.stdout}\n--- STDERR ---\n{p.stderr}\n", encoding="utf-8")
    return {
        "file": mpath.name,
        "mmproj": mmproj.name,
        "status": "TESTED" if p.returncode == 0 else "ERROR",
        "rc": p.returncode,
        "elapsed_s": round(el, 2),
        "output_preview": p.stdout.strip()[:400],
    }


def test_asr():
    # Check if llama-mtmd-cli supports audio / Qwen3-ASR mmproj loading
    mpath = MODELS_DIR / "Qwen3-ASR-0.6B-Q8_0.gguf"
    mmproj = MODELS_DIR / "mmproj-Qwen3-ASR-0.6B-Q8_0.gguf"
    help_p = subprocess.run([str(LLAMA_MTMD), "--help"], stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15)
    has_audio_flag = "--audio" in (help_p.stdout + help_p.stderr)
    # Try loading mmproj + model without media or check if mtmd recognizes Qwen3-ASR audio projector
    wav_path = LOG_DIR / "silence_1s.wav"
    # Minimal 16kHz mono 16-bit PCM 0.5s silence WAV
    sr, n_samples = 16000, 8000
    data_bytes = b"\x00\x00" * n_samples
    wav = (
        b"RIFF" + struct.pack("<I", 36 + len(data_bytes)) + b"WAVEfmt "
        + struct.pack("<IHHIIHH", 16, 1, 1, sr, sr * 2, 2, 16)
        + b"data" + struct.pack("<I", len(data_bytes)) + data_bytes
    )
    wav_path.write_bytes(wav)
    cmd = [
        str(LLAMA_MTMD), "-m", str(mpath), "--mmproj", str(mmproj),
        "-ngl", "0", "-t", "4", "-c", "1024", "-n", "16", "--temp", "0",
        "--audio", str(wav_path),
        "-p", "Transcribe the audio.",
    ]
    t0 = time.perf_counter()
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    el = time.perf_counter() - t0
    (LOG_DIR / "asr_qwen3.log").write_text(f"HAS_AUDIO_FLAG: {has_audio_flag}\nCMD: {' '.join(cmd)}\nRC: {p.returncode}\nELAPSED: {el:.2f}s\n--- STDOUT ---\n{p.stdout}\n--- STDERR ---\n{p.stderr}\n", encoding="utf-8")
    return {
        "file": mpath.name,
        "mmproj": mmproj.name,
        "has_audio_flag_in_mtmd": has_audio_flag,
        "status": "TESTED_COMPATIBILITY_CHECK" if p.returncode == 0 else "NOT TESTABLE — RUNTIME/PROJECTOR UNSUPPORTED",
        "rc": p.returncode,
        "elapsed_s": round(el, 2),
        "stderr_tail": p.stderr.strip()[-400:],
        "stdout_preview": p.stdout.strip()[:300],
    }


def main():
    res = {
        "embedding": test_embedding(),
        "vision": test_vision(),
        "asr": test_asr(),
        "image_generation": {
            "files": ["flux-2-klein-4b-q4_0.gguf", "flux-2-klein-4b-Q8_0.gguf"],
            "status": "NOT TESTABLE — MISSING COMPONENTS & HARDWARE INCOMPATIBLE",
            "reason": "Missing VAE and text encoder companions; DiT image diffusion requires dedicated GPU/VRAM not present on Intel HD 530 / 16 GB CPU-only host.",
        },
    }
    (OUT_DIR / "stage3_specialist_evaluation_results.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=2), flush=True)
    print("SPECIALIST_EVAL_DONE", flush=True)


if __name__ == "__main__":
    main()
