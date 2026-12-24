# Device validation: 2026-12-24

Read-only follow-up on POCO F7 Ultra (24122RKC7G), Android 17, OS4.0.3.0.XOMMIXM, AI Service 4.2.16_bbd2969_261028_exp. DroidBridge 0.9.2 with Shizuku shell; no root. No files deleted, moved, or changed by the diagnostic commands.

The original and revised Android shell scanner each exited 0 with empty stderr. The full stdout was returned as a DroidBridge reference and could not be retrieved via filesystem.read; a separate compact SHA-256 summary was successfully retrieved and is recorded below. Directory size reported by du: 7,237,322 KiB (approximately 7.41 decimal GB).

| Directory | Files with matching historical digest | Redundant copies |
|---|---:|---:|
| model/ai_search_model_qnn_8750/2 | 1 | 0 |
| model/ai_search_model_qnn_8750/5 | 1 | 0 |
| model/tag_model_dlc/1 | 69 | 68 |
| model/ocr_plus_qnn_minn_oversea/1 | 71 | 70 |
| plugin/ocr_plus_qnn_oversea/2 | 71 | 70 |

All five group digests match the historical values in [investigation.md](investigation.md). 213 files hashed across these groups; 208 redundant copies by content. Estimated logical duplicate bytes, using historical per-file sizes: 5,072,201,478 (not guaranteed reclaimable storage). The current AI Search v2 and v5 counts are one each.

No OCR, tagging, full reindexing, reboot or long-term recurrence tests were performed in this follow-up. No cleanup is approved by these results.

## Русский

Повторная диагностика без удаления: 213 файлов в пяти группах, 208 избыточных копий по содержимому. SHA-256 совпадают с историческими данными. Полная проверка OCR, тегов, переиндексации, перезагрузки и повторного накопления не проводилась. Автоматическое удаление не предусмотрено.
