import csv
import ctypes
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from ctypes import wintypes
from pathlib import Path

MODELS_DIR = Path(r"A:\MASTER AI\Models")
RUNTIME_DIR = Path(r"A:\MASTER AI\RYUJIN_AI\03_TOOLS\STAGE_03_LLAMA_CPP_PORTABLE\extracted")
OUT_DIR = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_03_REFERENCES")
LOG_DIR = OUT_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)
HASHES_PATH = Path(r"A:\MASTER AI\RYUJIN_AI\02_RESEARCH_AND_REFERENCES\STAGE_02_REFERENCES\model_sha256_hashes.json")

LLAMA_BENCH = RUNTIME_DIR / "llama-bench.exe"
LLAMA_COMPLETION = RUNTIME_DIR / "llama-completion.exe"
SAFETY_FLOOR_MB = 2000.0


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [
        ("dwLength", wintypes.DWORD),
        ("dwMemoryLoad", wintypes.DWORD),
        ("ullTotalPhys", ctypes.c_uint64),
        ("ullAvailPhys", ctypes.c_uint64),
        ("ullTotalPageFile", ctypes.c_uint64),
        ("ullAvailPageFile", ctypes.c_uint64),
        ("ullTotalVirtual", ctypes.c_uint64),
        ("ullAvailVirtual", ctypes.c_uint64),
        ("ullAvailExtendedVirtual", ctypes.c_uint64),
    ]


class PROCESS_MEMORY_COUNTERS(ctypes.Structure):
    _fields_ = [
        ("cb", wintypes.DWORD),
        ("PageFaultCount", wintypes.DWORD),
        ("PeakWorkingSetSize", ctypes.c_size_t),
        ("WorkingSetSize", ctypes.c_size_t),
        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
        ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
        ("PagefileUsage", ctypes.c_size_t),
        ("PeakPagefileUsage", ctypes.c_size_t),
    ]


kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
psapi = ctypes.WinDLL("psapi", use_last_error=True)


def get_mem_mb():
    st = MEMORYSTATUSEX()
    st.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    kernel32.GlobalMemoryStatusEx(ctypes.byref(st))
    return st.ullTotalPhys / (1024 * 1024), st.ullAvailPhys / (1024 * 1024)


def get_proc_peak_ws_mb(pid):
    PROCESS_QUERY_INFORMATION = 0x0400
    PROCESS_VM_READ = 0x0010
    h = kernel32.OpenProcess(PROCESS_QUERY_INFORMATION | PROCESS_VM_READ, False, pid)
    if not h:
        return 0.0
    try:
        pmc = PROCESS_MEMORY_COUNTERS()
        pmc.cb = ctypes.sizeof(PROCESS_MEMORY_COUNTERS)
        if psapi.GetProcessMemoryInfo(h, ctypes.byref(pmc), pmc.cb):
            return pmc.PeakWorkingSetSize / (1024 * 1024)
        return 0.0
    finally:
        kernel32.CloseHandle(h)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run_monitored(cmd, log_path: Path, timeout_s=420):
    t0 = time.perf_counter()
    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    min_free_mb = 999999.0
    peak_ws_mb = 0.0
    aborted_reason = None
    while proc.poll() is None:
        _, free_mb = get_mem_mb()
        if free_mb < min_free_mb:
            min_free_mb = free_mb
        ws = get_proc_peak_ws_mb(proc.pid)
        if ws > peak_ws_mb:
            peak_ws_mb = ws
        if free_mb < SAFETY_FLOOR_MB:
            aborted_reason = f"SAFETY_FLOOR_BREACH: free_ram={free_mb:.1f} MB < {SAFETY_FLOOR_MB} MB"
            proc.kill()
            break
        if time.perf_counter() - t0 > timeout_s:
            aborted_reason = f"TIMEOUT_EXCEEDED: > {timeout_s}s"
            proc.kill()
            break
        time.sleep(0.2)
    out, err = proc.communicate()
    elapsed = time.perf_counter() - t0
    _, post_free_mb = get_mem_mb()
    if post_free_mb < min_free_mb:
        min_free_mb = post_free_mb
    log_path.write_text(
        f"CMD: {' '.join(cmd)}\nELAPSED_S: {elapsed:.3f}\nRC: {proc.returncode}\nABORTED: {aborted_reason}\n"
        f"PEAK_WS_MB: {peak_ws_mb:.2f}\nMIN_FREE_RAM_MB: {min_free_mb:.2f}\n"
        f"--- STDOUT ---\n{out}\n--- STDERR ---\n{err}\n",
        encoding="utf-8",
    )
    return proc.returncode, out, err, elapsed, peak_ws_mb, min_free_mb, aborted_reason


def main():
    model_hashes = {}
    if HASHES_PATH.exists():
        raw_h = json.loads(HASHES_PATH.read_text(encoding="utf-8-sig"))
        for entry in raw_h:
            model_hashes[entry["FileName"]] = entry["SHA256"].lower()

    total_mb, free_mb = get_mem_mb()
    ver_proc = subprocess.run([str(LLAMA_BENCH), "--version"], capture_output=True, text=True)
    env_snap = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "os": platform.platform(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "total_ram_mb": round(total_mb, 2),
        "initial_free_ram_mb": round(free_mb, 2),
        "safety_floor_mb": SAFETY_FLOOR_MB,
        "runtime_tag": "b13024",
        "runtime_dir": "03_TOOLS/STAGE_03_LLAMA_CPP_PORTABLE/extracted",
        "runtime_version_output": (ver_proc.stdout + ver_proc.stderr).strip(),
        "llama_bench_sha256": sha256_file(LLAMA_BENCH),
        "llama_completion_sha256": sha256_file(LLAMA_COMPLETION),
    }
    (OUT_DIR / "stage3_environment_snapshot.json").write_text(json.dumps(env_snap, indent=2), encoding="utf-8")

    # Priority A + Priority B benchmark queue: (filename, tier, min_free_gib, test_4k)
    queue = [
        ("qwen3-0.6b-q4_k_m.gguf", "Priority A", 3.5, True),
        ("qwen2.5-1.5b-instruct-q4_k_m.gguf", "Priority A", 4.5, True),
        ("Qwen3-1.7B-Q4_K_M.gguf", "Priority A", 4.5, False),
        ("SmolLM2-1.7B-Instruct-Q4_K_M.gguf", "Priority A", 4.5, False),
        ("Qwen2.5-Coder-1.5B-Instruct-Q3_K_M.gguf", "Priority A", 4.5, False),
        ("Qwen2.5-Math-1.5B-Instruct-Q4_K_M.gguf", "Priority A", 4.5, False),
        ("qwen2.5-coder-3b-instruct-q4_k_m (1).gguf", "Priority B", 5.8, False),
        ("phi-4-mini-instruct-q4_k_m.gguf", "Priority B", 5.8, False),
        ("Qwen3-4B-Q4_K_M.gguf", "Priority B", 6.5, False),
    ]

    all_results = []
    csv_rows = []

    for fname, tier, min_gib, test_4k in queue:
        mpath = MODELS_DIR / fname
        _, cur_free_mb = get_mem_mb()
        cur_free_gib = cur_free_mb / 1024.0
        slug = fname.replace(".gguf", "").replace(" ", "_")

        if not mpath.exists():
            all_results.append({"file": fname, "tier": tier, "status": "MISSING_FILE"})
            continue

        if cur_free_gib < min_gib:
            print(f"[SKIP] {fname}: free_ram={cur_free_gib:.2f} GiB < gate {min_gib} GiB", flush=True)
            all_results.append({
                "file": fname,
                "sha256": model_hashes.get(fname, ""),
                "tier": tier,
                "status": "NOT TESTED — RESOURCE GATE",
                "pre_free_ram_gib": round(cur_free_gib, 3),
                "admission_gate_gib": min_gib,
            })
            csv_rows.append([fname, tier, "NOT TESTED — RESOURCE GATE", round(cur_free_gib, 3), min_gib, "", "", "", "", "", "", ""])
            continue

        print(f"[RUN] {fname} (free={cur_free_gib:.2f} GiB >= {min_gib} GiB)", flush=True)
        bench_entries = []
        elapsed = 0.0
        peak_ws = 0.0
        min_free = 999999.0
        aborted = None

        # 1) 2-thread and 4-thread baseline (-d 0, 3 reps each)
        for th in ("2", "4"):
            if aborted:
                break
            bcmd = [
                str(LLAMA_BENCH), "-m", str(mpath),
                "-ngl", "0", "-t", th, "-p", "128", "-n", "32", "-d", "0", "-r", "3", "-o", "json",
            ]
            rc_i, out_i, err_i, el_i, ws_i, mf_i, ab_i = run_monitored(bcmd, LOG_DIR / f"bench_{slug}_d0_t{th}.log", timeout_s=600)
            elapsed += el_i
            peak_ws = max(peak_ws, ws_i)
            min_free = min(min_free, mf_i)
            if ab_i:
                aborted = ab_i
            if out_i.strip().startswith("["):
                try:
                    bench_entries.extend(json.loads(out_i))
                except Exception:
                    pass

        # 2) Context-depth 2048 at 4 threads (3 reps for <=1.7B, 1 rep for >=3B)
        if not aborted:
            reps_d2k = "3" if min_gib <= 4.5 else "1"
            bench_d2k = [
                str(LLAMA_BENCH), "-m", str(mpath),
                "-ngl", "0", "-t", "4", "-p", "128", "-n", "32", "-d", "2048", "-r", reps_d2k, "-o", "json",
            ]
            rc2, out2, err2, el2, ws2, mf2, ab2 = run_monitored(bench_d2k, LOG_DIR / f"bench_{slug}_d2048.log", timeout_s=600)
            elapsed += el2
            peak_ws = max(peak_ws, ws2)
            min_free = min(min_free, mf2)
            if ab2:
                aborted = ab2
            if out2.strip().startswith("["):
                try:
                    bench_entries.extend(json.loads(out2))
                except Exception:
                    pass

        # 3) Optional 4096 depth for small Priority A models (1 rep)
        if test_4k and not aborted:
            bench_d4k = [
                str(LLAMA_BENCH), "-m", str(mpath),
                "-ngl", "0", "-t", "4", "-p", "128", "-n", "32", "-d", "4096", "-r", "1", "-o", "json",
            ]
            rc4, out4, err4, el4, ws4, mf4, ab4 = run_monitored(bench_d4k, LOG_DIR / f"bench_{slug}_d4096.log", timeout_s=600)
            elapsed += el4
            peak_ws = max(peak_ws, ws4)
            min_free = min(min_free, mf4)
            if ab4:
                aborted = ab4
            if out4.strip().startswith("["):
                try:
                    bench_entries.extend(json.loads(out4))
                except Exception:
                    pass

        # Cold-start + single-turn completion check
        comp_cmd = [
            str(LLAMA_COMPLETION),
            "-m", str(mpath),
            "-ngl", "0",
            "-t", "4",
            "-c", "2048",
            "-p", "State the capital of France in one word.",
            "-n", "16",
            "-no-cnv",
            "--temp", "0",
            "--seed", "42",
            "--no-display-prompt",
            "--simple-io",
        ]
        c_rc, c_out, c_err, c_elapsed, c_ws, c_min_free, c_abort = run_monitored(comp_cmd, LOG_DIR / f"cold_{slug}.log", timeout_s=180)

        status = "ABORTED" if (aborted or c_abort) else ("TESTED" if bench_entries else "ERROR")
        rec = {
            "file": fname,
            "sha256": model_hashes.get(fname, ""),
            "tier": tier,
            "status": status,
            "pre_free_ram_gib": round(cur_free_gib, 3),
            "admission_gate_gib": min_gib,
            "bench_elapsed_s": round(elapsed, 2),
            "bench_peak_ws_mb": round(peak_ws, 2),
            "bench_min_free_ram_mb": round(min_free, 2),
            "bench_aborted": aborted,
            "cold_start_total_s": round(c_elapsed, 2),
            "cold_start_peak_ws_mb": round(c_ws, 2),
            "cold_start_rc": c_rc,
            "bench_records": bench_entries,
        }
        all_results.append(rec)

        for b in bench_entries:
            csv_rows.append([
                fname, tier, status, round(cur_free_gib, 3), min_gib,
                b.get("n_threads"), b.get("n_depth"), b.get("n_prompt"), b.get("n_gen"),
                round(b.get("avg_ts", 0.0), 2), round(b.get("stddev_ts", 0.0), 2),
                round(peak_ws, 2),
            ])

    (OUT_DIR / "stage3_live_benchmark_results.json").write_text(json.dumps(all_results, indent=2), encoding="utf-8")
    with (OUT_DIR / "stage3_live_benchmark_results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["file", "tier", "status", "pre_free_ram_gib", "admission_gate_gib", "n_threads", "n_depth", "n_prompt", "n_gen", "avg_ts", "stddev_ts", "peak_ws_mb"])
        w.writerows(csv_rows)
    print("BENCHMARK_HARNESS_DONE")


if __name__ == "__main__":
    main()
