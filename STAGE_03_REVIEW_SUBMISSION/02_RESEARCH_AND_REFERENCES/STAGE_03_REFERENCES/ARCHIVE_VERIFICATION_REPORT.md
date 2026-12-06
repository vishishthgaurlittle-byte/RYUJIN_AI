# RYUJIN — Stage 3 Archive & Line-Ending Verification Report

**Status:** Stage 3 NOT ACCEPTED (Audit Corrections Applied)  
**Target Branch:** `stage-03/review-submission` (Baseline Commit: `e9100f34ed55db0ae50944c216a7f642c1263dee`)  
**Finding Addressed:** `AUD-S3-007` (JSON byte-size and hash discrepancy between Git-hosted files and ZIP archive)

---

## 1. Root Cause of Byte-Size Discrepancy

Windows tooling and Python `json.dump(..., indent=2)` on Windows emit `CRLF` (`\r\n`) line endings on disk, whereas Git's default text normalization (`core.autocrlf` / Git object storage) stores `LF` (`\n`) blobs in the remote repository.

- `STAGE_03_CHATGPT_REVIEW_PACKAGE.zip` packages the exact Windows on-disk `CRLF` files.
- GitHub raw / blob views serve the `LF`-normalized Git object bytes.
- Consequently, every `CRLF` line ending accounts for a 1-byte difference (`\r` stripped) between the ZIP entry size and the Git blob size, and shifts the raw SHA-256 digest of text/JSON files.

---

## 2. Reconciled JSON & Evidence Byte Sizes and SHA-256 Digests

| File | Local / ZIP Bytes (`CRLF`) | CRLF Count | Git Normalized Bytes (`LF`) | Local / ZIP SHA-256 | Git `LF` SHA-256 |
| --- | ---: | ---: | ---: | --- | --- |
| `stage3_arch_kv_analysis.json` | 19,493 | 628 | 18,865 | `904BFB059FFB935FF5DEFEEDC6039CA914E8FD6833A8F88B00E862AC00C2CC67` | `B628A4DCDFCDFBA290B163C76FC41DF51E27F02FFD20A0A68ABBC2BF7887730B` |
| `stage3_tensor_flags.json` | 43,437 | 1,024 | 42,413 | `28EE7D04C06BE7F58DBEB21AA30E1F45696F2169B8F084B9D1E595C2F503BEB6` | `A89524B36902ABDD988723B22801082B74B5EDF083550E3A8CA310C87D502140` |
| `gguf_forensic_metadata.json` | 55,794 | 1,803 | 53,991 | `DEA9E25A00A7A4C2FB10F695B7D0D742CC83DC06EFC153397A6D50566D92A092` | `0918AC5D37A13002FD621597C1BD549ADEB550AF8FEBAA1BE932E2CF303FA65D` |
| `model_sha256_hashes.json` | 3,654 | 97 | 3,554 | `94F203616D998F2650BD5FDAD3D476EBF5EDAA90754884DBA07701A2F9CB09DF` | `1E48A1791FBCFFCBB0E6E0EB12A85379D39C446801B898931C6F374D9F5BAB05` |

*Note: For `model_sha256_hashes.json`, `3,654 - 97 = 3,557`; the additional 3-byte difference (`3,554` UTF-8 bytes) reflects UTF-8 encoding without BOM when re-encoded by `[System.Text.Encoding]::UTF8.GetBytes`.*

---

## 3. Verification Procedure

To verify archive integrity independently without false mismatches from line-ending normalization:
1. Extract `STAGE_03_CHATGPT_REVIEW_PACKAGE.zip` and compare extracted file bytes/SHA-256 directly against `STAGE_03_REVIEW_PACKAGE_MANIFEST.md` (which records the exact `CRLF` on-disk / ZIP entry hashes and byte sizes).
2. When comparing against GitHub `raw` / `LF` blobs, normalize `CRLF` to `LF` before hashing, or compare parsed JSON canonical contents.
