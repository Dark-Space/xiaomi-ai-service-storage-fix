# Usage / Использование

## Read-only scanner

Requires Python 3.9+ and a locally accessible Taiyi directory (or a local copy). The scanner does not connect to Android automatically and does not delete anything.

```sh
python scripts/scan.py /path/to/taiyi
python -m unittest discover -s tests -v
```

Groups are restricted to the same directory, size and SHA-256. Potential redundant bytes are an estimate, not authorization to delete. Copying the full directory may require substantial disk space. Android storage permissions vary.

## Диагностика

Требуется Python 3.9+ и доступный локальный каталог Taiyi либо его копия. Скрипт не подключается к Android автоматически и ничего не удаляет. Команды запуска приведены выше.

Группы формируются по каталогу, размеру и SHA-256. Потенциально освобождаемый объём не является разрешением на удаление.

## Cleanup / Очистка

Automated cleanup is not released. Before any manual experiment, preserve a verified backup, retain canonical files and distinct hashes, check for active downloads, and verify AI functionality after each small batch. Stop on errors.

Автоматическая очистка пока не выпущена. Перед ручным экспериментом необходима проверенная резервная копия, сохранение оригиналов и уникальных моделей, проверка активных загрузок и AI-функций после каждой небольшой партии. При ошибках остановитесь.
