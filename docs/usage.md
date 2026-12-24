# Usage / Использование

## Read-only scanner

Requires Python 3.12+ and a locally accessible Taiyi directory (or a local copy). The scanner does not connect to Android automatically and does not delete anything.

```sh
python scripts/scan.py /path/to/taiyi
python -m unittest discover -s tests -v
```

Groups are restricted to the same directory, size and SHA-256. Potential redundant bytes are an estimate, not authorization to delete. Copying the full directory may require substantial disk space. Android storage permissions vary.

## Диагностика

Требуется Python 3.12+ и доступный локальный каталог Taiyi либо его копия. Скрипт не подключается к Android автоматически и ничего не удаляет. Команды запуска приведены выше.

Группы формируются по каталогу, размеру и SHA-256. Потенциально освобождаемый объём не является разрешением на удаление.

## Cleanup / Очистка

Automated cleanup is not released. Before any manual experiment, preserve a verified backup, retain canonical files and distinct hashes, check for active downloads, and verify AI functionality after each small batch. Stop on errors.

Автоматическая очистка пока не выпущена. Перед ручным экспериментом необходима проверенная резервная копия, сохранение оригиналов и уникальных моделей, проверка активных загрузок и AI-функций после каждой небольшой партии. При ошибках остановитесь.

## Android via ADB / Android через ADB

Connect an authorized device with USB debugging enabled. From the repository directory:

```sh
adb devices
adb shell sh -s < scripts/scan-android.sh
```

The second command uses shell input redirection (Bash or Windows cmd; not PowerShell). It streams the script without copying model files or deleting anything. Output includes directory sizes and individual SHA-256 hashes, not an automatically approved deletion list. Full hashing can take time.

Подключите авторизованное устройство с отладкой USB. Вторая команда выполняет диагностику непосредственно на телефоне без копирования моделей и удаления файлов. Результат содержит размеры каталогов и контрольные суммы. Для PowerShell используйте cmd или Bash.

## Scanner limits / Ограничения сканера

The Python scanner skips symlinks, hard-linked files and empty files; hashes only same-directory, same-size candidates. File metadata is checked before and after hashing; Windows cross-handle comparison uses size and modification time because inode/device metadata may differ between APIs. This is not an atomic snapshot. Run against a quiescent directory. Android output is raw hashes; it is not a deletion manifest. Directory sizes are in KiB.

Python-сканер пропускает символические и жёсткие ссылки, пустые файлы, проверяет только кандидатов одинакового размера в одном каталоге. Проверка изменений не заменяет атомарный снимок. Android-скрипт выдаёт контрольные суммы, а не список разрешённых к удалению файлов.
