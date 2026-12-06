# RYUJIN — Stage 3 Archive & Line-Ending Verification Report

**Status:** Stage 3 NOT ACCEPTED (Second Audit Corrections Applied)  
**Target Branch:** `stage-03/review-submission` (Baseline Commit: `8b880cf31f1916a0e59c9c5b9c66003bc7d0bbeb`)  
**Findings Addressed:** `AUD-S3-007`, `AUD-S3-009`

---

## 1. Root Cause of Byte-Size Discrepancy

Windows tooling and Python `json.dump(..., indent=2)` on Windows emit `CRLF` (`0x0D 0x0A`) line endings on disk, whereas Git's default text normalization (`core.autocrlf` / Git object storage) strips `0x0D` (`\r`) before `\n` and stores `LF` (`0x0A`) blobs in the remote repository.

- `STAGE_03_CHATGPT_REVIEW_PACKAGE.zip` and `STAGE_03_REVIEW_PACKAGE_MANIFEST.md` record the **exact Windows on-disk `CRLF` bytes** and their SHA-256 digests.
- GitHub remote blobs (`git cat-file blob` / GitHub Git Data API) store the **`LF`-normalized** bytes (removing 1 byte per `CRLF` line ending while preserving any leading UTF-8 BOM).

### BOM & `AUD-S3-009` Correction (`model_sha256_hashes.json`)
- `model_sha256_hashes.json` begins with a 3-byte UTF-8 BOM (`EF BB BF`).
- On disk (`CRLF`), the file is **3,654 bytes** with **97** `CRLF` line endings.
- Git `CRLF`→`LF` normalization strips the 97 `0x0D` bytes while preserving the 3-byte BOM:  
  `3,654 - 97 = 3,557` bytes.
- An earlier verification draft mistakenly re-encoded the file via `[System.Text.Encoding]::UTF8.GetBytes(...)` after `ReadAllText`, which stripped the 3-byte BOM (`3,554` bytes) and produced an incorrect arithmetic statement and wrong LF SHA-256.
- Direct byte-level verification against `git cat-file blob HEAD:STAGE_03_REVIEW_SUBMISSION/02_RESEARCH_AND_REFERENCES/STAGE_02_REFERENCES/model_sha256_hashes.json` confirms **3,557 bytes** and SHA-256 `209407DBA0F7E56DADA259606686EB43E8778E6B70DB1AAA7BDB8E571493C242`.

---

## 2. Reconciled JSON & Evidence Byte Sizes and SHA-256 Digests

| File | Local / ZIP Bytes (`CRLF`) | CRLF Count | Git Blob Bytes (`LF`) | Local / ZIP SHA-256 | Git `LF` Blob SHA-256 | Git Blob SHA-1 |
| --- | ---: | ---: | ---: | --- | --- | --- |
| `stage3_arch_kv_analysis.json` | 26,169 | 723 | 25,446 | `B146FBCAA6437304231B1230B04A067CC733F01744416906D2EDA87E24AC98F5` | `7C3979A9CCF6767163C4B3B6FC1E17E73A582BBC2DAC85247B69FE50A317C751` | Verified post-commit |
| `stage3_tensor_flags.json` | 43,437 | 1,024 | 42,413 | `28EE7D04C06BE7F58DBEB21AA30E1F45696F2169B8F084B9D1E595C2F503BEB6` | `A89524B36902ABDD988723B22801082B74B5EDF083550E3A8CA310C87D502140` | `33507a5058efead8f1719531a0618fbb6890d1ee` |
| `gguf_forensic_metadata.json` | 55,794 | 1,803 | 53,991 | `DEA9E25A00A7A4C2FB10F695B7D0D742CC83DC06EFC153397A6D50566D92A092` | `0918AC5D37A13002FD621597C1BD549ADEB550AF8FEBAA1BE932E2CF303FA65D` | `b14a118e347335dd0686b15d38b8aad011ed6c16` |
| `model_sha256_hashes.json` | 3,654 | 97 | 3,557 | `94F203616D998F2650BD5FDAD3D476EBF5EDAA90754884DBA07701A2F9CB09DF` | `209407DBA0F7E56DADA259606686EB43E8778E6B70DB1AAA7BDB8E571493C242` | `6aa6a9203937eb0b62c43b40c7bb34f0c72cada1` |

*(Note: `stage3_arch_kv_analysis.json` is regenerated for `AUD-S3-011` prior to the final commit; its exact local/ZIP bytes and SHA-256 are recorded in `STAGE_03_REVIEW_PACKAGE_MANIFEST.md` and verified against `git cat-file blob` after commit.)*

---

## 3. Manifest, ZIP, and Remote Git Blob Relationship

1. **Manifest (`STAGE_03_REVIEW_PACKAGE_MANIFEST.md`) ↔ ZIP (`STAGE_03_CHATGPT_REVIEW_PACKAGE.zip`):** 1:1 exact byte-for-byte match (`CRLF` on-disk bytes packaged without line-ending translation).
2. **ZIP ↔ Remote Git Blobs:** Binary files (`.zip`) are identical byte-for-byte; text/JSON files in Git have `0x0D` stripped from `CRLF` pairs (`git_bytes = local_bytes - crlf_count`) while preserving any UTF-8 BOM.
