# v0.1.0 - Read-only diagnostics

First diagnostic-only release, not a firmware fix or automated cleanup utility.

- Local Python scanner with SHA-256 grouping, conservative hard-link and symlink handling, and file-change detection.
- Direct Android shell scanner with no deletion or app-data modification.
- Cross-platform CI on Python 3.12 and 3.13; release job runs only after all matrix jobs succeed.
- MIT license for the repository's original code and documentation.
- Real-device read-only follow-up on POCO F7 Ultra: [device validation](https://github.com/Dark-Space/xiaomi-ai-service-storage-fix/blob/v0.1.0/docs/device-validation.md).

Known limitations: same content does not prove a file path is disposable. Local scans are not atomic snapshots of a live directory; Android output is raw diagnostic data. No automated cleanup, backup/restore, OCR, tagging, reindexing, reboot or recurrence prevention validation. Do not delete files based only on this report.
