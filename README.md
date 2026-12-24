# Xiaomi AI Service Storage Fix

**English** | [Русский](docs/README.ru.md)

![Status](https://img.shields.io/badge/status-diagnostics-blue)
![Root](https://img.shields.io/badge/root-not%20required-green)

Independent investigation of duplicate Taiyi AI model downloads on HyperOS.

## Verified case: POCO F7 Ultra

- HyperOS 4.0.3.0.XOMMIXM.D02 (Global, Android 17)
- Xiaomi AI Service: 4.2.16_bbd2969_261028_exp
- Device region: France
- Package: `com.xiaomi.aiservice`

| Finding | Result |
|---|---:|
| Reported app storage | 41.07 GB |
| Files hashed in four duplicate groups | 277 |
| Redundant copies identified | 273 |
| AI Search copies removed | 65 |
| AI Search file bytes reclaimed | 32.33 GB |
| Other redundant copies left untouched | 208 |

All GB values in this table use decimal units.

## Documentation

- [Technical investigation](docs/investigation.md)
- [Russian documentation](docs/README.ru.md)
- [Related independent investigation](https://github.com/drydeuterium/xiaomi-taiyi-problem/issues/1)

## Safety

This is an unofficial research project, not a Xiaomi firmware patch. The cleanup was performed in small batches using shell access through Shizuku, preserving canonical files and distinct SHA-256 hashes. Gallery search returned the same eight results after each batch. Full OCR, reindexing and reboot tests remain outstanding.

Do not delete the entire Taiyi directory or assume that matching filenames imply identical content. No automated deletion tool is released yet.

## Contributing

Open an issue with your device, complete firmware version, AI Service version, region, storage usage and anonymized diagnostic results. Do not upload personal photos, account identifiers or proprietary model binaries.

## Status

Root cause and recurrence prevention are not yet established. This repository documents the observed problem and a cautious mitigation.

## Visual evidence

| Before | After |
|:---:|:---:|
| <img src="assets/screenshots/before.jpg" width="300"> | <img src="assets/screenshots/after.jpg" width="300"> |

HyperOS UI: 40.58 GB before and 8.71 GB after (31.87 GB difference). This is separate from the exact removed file byte count.

## Tools and development

- [Read-only scanner and usage](docs/usage.md)
- [Scanner source](scripts/scan.py)
- [Changelog](CHANGELOG.md)
- [Cross-platform test workflow](.github/workflows/tests.yml)

![Tests](https://github.com/Dark-Space/xiaomi-ai-service-storage-fix/actions/workflows/tests.yml/badge.svg)

The local scanner and direct ADB diagnostic are read-only. See the [device validation](docs/device-validation.md), [release notes](docs/RELEASE-0.1.0.md), and [MIT license](LICENSE). Automated cleanup and a stable mitigation release remain pending.
