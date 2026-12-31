# Archive Evidence Toolkit

[![Тесты](https://github.com/sokol1000letiya/archive-evidence-toolkit/actions/workflows/test.yml/badge.svg)](https://github.com/sokol1000letiya/archive-evidence-toolkit/actions/workflows/test.yml)
[![Лицензия: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Небольшой воспроизводимый инструмент для превращения рукописных исторических сканов в проверяемые исследовательские данные.

Каждая запись хранит источник, операцию, текст, числовые значения, страницу PDF, архивный лист и статус неопределённости. Идентификатор операции позволяет распознать ситуацию, когда одна поставка или продажа повторно записана в письме, ведомости и годовой таблице.

Добавлены слои записи (`source`, `operation`, `summary`), очередь проверки, статусы рецензирования и экспорты CSV, JSON, Markdown, Obsidian и DOCX.

В репозитории находятся код, схема, тесты и синтетический пример. Архивные сканы и закрытые исследовательские заметки сюда не включаются.

## Зачем нужен проект

Одна историческая операция может повторяться в письме, ведомости и поздней
сводке. Если свести эти записи в одну строку, появляются двойной счёт и
непроверяемые цифры. Toolkit сохраняет три связанных, но не смешанных слоя:
`источник -> операция -> сводка`. Локатор страницы остаётся у каждой записи,
а `operation_id` показывает повторы без удаления источника. Неразборчивое
чтение остаётся явной неопределённостью, а не превращается автоматически в
«точный» факт.

Проект рассчитан на архивы, библиотеки, музеи, генеалогические и
цифрово-гуманитарные проекты, которым нужен небольшой проверяемый слой данных
вместо непрозрачной таблицы.

## Запуск

```bash
python3 -m archive_evidence validate examples/sample_records.jsonl
python3 -m archive_evidence deduplicate examples/sample_records.jsonl
python3 -m archive_evidence export examples/sample_records.jsonl --format csv --output /tmp/archive.csv
python3 -m archive_evidence report examples/demo_corpus.jsonl --output /tmp/archive-report.html
./scripts/demo.sh
```

Демо использует только синтетические данные и работает без сети. Оно проверяет
данные, строит аудит повторов и делает CSV/Markdown-экспорты.

Команда `report` создаёт автономный HTML-отчёт с цепочками операций,
неопределёнными чтениями, конфликтами и ссылками на страницы источников.
Формальная JSON Schema находится в `schema/evidence-record.schema.json`, а
детерминированный benchmark запускается командой
`python3 benchmarks/run_benchmark.py`.

Workflow `build-demo` собирает этот синтетический HTML-аудит и прикладывает его
к успешному запуску Actions как скачиваемый artifact. В нём нет закрытых
сканов, внешнего JavaScript и трекеров. GitHub Pages можно включить позже,
если понадобится постоянный публичный URL.

Подробный план находится в [ROADMAP.md](ROADMAP.md), правила безопасного
сообщения об уязвимостях — в [SECURITY.md](SECURITY.md), а правила участия — в
[CONTRIBUTING.md](CONTRIBUTING.md).
