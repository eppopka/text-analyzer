"""Создание текстового отчёта о содержимом файла."""

import argparse
from collections import Counter
from pathlib import Path
import re


def analyze(text: str) -> str:
    words = re.findall(r"[^\W\d_]+", text.lower())
    frequencies = Counter(words)
    lines = ["# Анализ текста", "", f"Строк: {len(text.splitlines())}",
             f"Слов: {len(words)}", f"Уникальных слов: {len(frequencies)}", "",
             "## Частые слова"]
    lines.extend(f"- {word}: {count}" for word, count in
                 sorted(frequencies.items(), key=lambda item: (-item[1], item[0]))[:10])
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Создать отчёт по текстовому файлу")
    parser.add_argument("input", type=Path, help="Текстовый файл в кодировке UTF-8")
    parser.add_argument("output", type=Path, help="Путь к отчёту Markdown")
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error("Входной файл и отчёт должны быть разными")
    report = analyze(args.input.read_text(encoding="utf-8"))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")
    print(f"Отчёт сохранён: {args.output}")


if __name__ == "__main__":
    main()
