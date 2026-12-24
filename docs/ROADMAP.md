# Roadmap / План разработки

## 0.1: Read-only diagnostics / Диагностика
- Local Python scanner and Android shell diagnostic.
- Verify on Windows, Linux, macOS and a real Android device.
- Collect anonymized reports from different firmware versions.

## 0.2: Controlled cleanup / Контролируемая очистка
- Explicit dry run and user-approved file manifest.
- Preserve canonical names and every distinct hash.
- Verified backup and restoration procedure.
- Reject changing files, symlinks and paths outside the approved directory.
- Small batches, rehash before each operation, stop on errors.
- Test Gallery search, OCR, tagging, reindexing and reboot.

## 1.0: Stable release / Стабильный релиз
- Verify recurrence monitoring and recovery.
- Document tested devices and known limitations.
- Choose a license with the repository owner.
- Publish only after acceptance tests pass.

No automated deletion is currently supported. Автоматическое удаление пока не поддерживается.
