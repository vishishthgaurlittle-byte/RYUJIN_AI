# RYUJIN — Stage 3 Archive & Line-Ending Verification Report

**Status:** Stage 3 NOT ACCEPTED (Final Documentation Corrections Applied)  
**Target Branch:** `stage-03/review-submission` (Baseline Commit: `65971e1e7611f52abac9b566b492abaf72dd8195`)  
**Findings Addressed:** `AUD-S3-008`, `AUD-S3-009`, `AUD-S3-015`, `AUD-S3-016`

---

## 1. Binary Container vs. Text File Normalization (`AUD-S3-016`)

To prevent ambiguity between archive containers and text blobs, this report strictly distinguishes four artifact types:
1. **Original Text Files (Markdown, JSON, Python):** Stored on Windows with `CRLF` (`0x0D 0x0A`) line endings.
2. **Git Blob Representations of Text Files:** Git's `CRLF`→`LF` normalization applies **only to eligible text files** (`*.md`, `*.json`, `*.py`), stripping `0x0D` from each `CRLF` pair (`git_bytes = local_bytes - crlf_count`) while preserving any leading UTF-8 BOM (`EF BB BF`).
3. **ZIP Archive (`STAGE_03_CHATGPT_REVIEW_PACKAGE.zip`):** A **binary container**. Git treats `.zip` as binary (`-text`) and performs **no** `CRLF`→`LF` normalization on the archive container itself. Its Git blob byte size and SHA-256 are **byte-for-byte identical** to the local binary `.zip` file. Inside the ZIP, the packaged entries preserve the exact Windows on-disk `CRLF` bytes of each source file.
4. **Manifest (`STAGE_03_REVIEW_PACKAGE_MANIFEST.md`):** A separate text document recording the exact `CRLF` byte sizes and SHA-256 digests of the packaged internal ZIP entries (plus a separate binary size and SHA-256 for the `.zip` container itself).

### BOM & `AUD-S3-009` Correction (`model_sha256_hashes.json`)
- `model_sha256_hashes.json` begins with a 3-byte UTF-8 BOM (`EF BB BF`).
- On disk (`CRLF`), the file is **3,654 bytes** with **97** `CRLF` line endings.
- Git `CRLF`→`LF` normalization strips the 97 `0x0D` bytes while preserving the 3-byte BOM: `3,654 - 97 = 3,557` bytes.
- Verified directly against `git cat-file blob` (`3,557` bytes, SHA-256 `209407DBA0F7E56DADA259606686EB43E8778E6B70DB1AAA7BDB8E571493C242`, Git blob SHA-1 `6aa6a9203937eb0b62c43b40c7bb34f0c72cada1`).

---

## 2. Reconciled JSON Evidence Table (`AUD-S3-015`)

Exactly **4** JSON evidence files in the Stage 3 review package exhibit local-versus-Git byte-size differences (historically `3` in `e9100f3`, increased to `4` when `stage3_tensor_flags.json` was added in `8b880cf`):

| Filename | Original local bytes | Git blob bytes | CRLF changes | BOM status | Verified SHA-256 | Explanation |
|---|---:|---:|---:|---|---|---|
| `stage3_arch_kv_analysis.json` | 26,169 | 25,446 | 723 | None (UTF-8 no BOM) | Local: `B146FBCAA6437304231B1230B04A067CC733F01744416906D2EDA87E24AC98F5` <br> Git `LF`: `7C3979A9CCF6767163C4B3B6FC1E17E73A582BBC2DAC85247B69FE50A317C751` | Git `CRLF`→`LF` removed 723 `0x0D` bytes (`26,169 - 723 = 25,446`) |
| `stage3_tensor_flags.json` | 43,437 | 42,413 | 1,024 | None (UTF-8 no BOM) | Local: `28EE7D04C06BE7F58DBEB21AA30E1F45696F2169B8F084B9D1E595C2F503BEB6` <br> Git `LF`: `A89524B36902ABDD988723B22801082B74B5EDF083550E3A8CA310C87D502140` | Git `CRLF`→`LF` removed 1,024 `0x0D` bytes (`43,437 - 1,024 = 42,413`) |
| `gguf_forensic_metadata.json` | 55,794 | 53,991 | 1,803 | None (UTF-8 no BOM) | Local: `DEA9E25A00A7A4C2FB10F695B7D0D742CC83DC06EFC153397A6D50566D92A092` <br> Git `LF`: `0918AC5D37A13002FD621597C1BD549ADEB550AF8FEBAA1BE932E2CF303FA65D` | Git `CRLF`→`LF` removed 1,803 `0x0D` bytes (`55,794 - 1,803 = 53,991`) |
| `model_sha256_hashes.json` | 3,654 | 3,557 | 97 | UTF-8 BOM (`EF BB BF`) | Local: `94F203616D998F2650BD5FDAD3D476EBF5EDAA90754884DBA07701A2F9CB09DF` <br> Git `LF`: `209407DBA0F7E56DADA259606686EB43E8778E6B70DB1AAA7BDB8E571493C242` | Git `CRLF`→`LF` removed 97 `0x0D` bytes while preserving 3-byte BOM (`3,654 - 97 = 3,557`) |

---

## 3. Verification Procedure

1. **ZIP Binary Verification:** Verify `STAGE_03_CHATGPT_REVIEW_PACKAGE.zip` as a binary file using its exact byte size and SHA-256 (identical locally and in Git).
2. **Internal ZIP Entries Verification:** Extract or inspect entries inside `STAGE_03_CHATGPT_REVIEW_PACKAGE.zip` and compare each entry's uncompressed byte size and SHA-256 against `STAGE_03_REVIEW_PACKAGE_MANIFEST.md`.
3. **Git Text Blob Verification:** Verify remote Git text blobs against the `Git LF` hashes above (or normalize `CRLF`→`LF` locally while preserving any UTF-8 BOM).
