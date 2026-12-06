# Сдача проекта

[Репозиторий](https://github.com/eppopka/text-analyzer). Анализатор текста создаёт Markdown-отчёт о строках, словах и частотности слов. Программа, тесты и процессы созданы для задания.

- [Quality CI](.github/workflows/quality.yml): unittest проверяет результаты анализа, py_compile проверяет синтаксис. [Успешный запуск](https://github.com/eppopka/text-analyzer/actions/runs/47674519108), результаты команд видны в журнале.
- [Project CI](.github/workflows/project.yml): обрабатывает `data/sample.txt` при отправке изменений или ручном запуске. [Успешный запуск и отчёт](https://github.com/eppopka/text-analyzer/actions/runs/47674519134): скачайте артефакт `text-report` в разделе Artifacts.
- [Декларация моделей ИИ](AI_MODELS.md).

Последние запуски актуальной версии находятся на вкладке [Actions](https://github.com/eppopka/text-analyzer/actions).
