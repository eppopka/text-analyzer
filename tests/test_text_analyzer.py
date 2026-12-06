import unittest

from src.text_analyzer import analyze


class TestTextAnalyzer(unittest.TestCase):
    def test_counts_russian_words_and_lines(self):
        report = analyze("Привет, мир!\nПривет мир 123.\n")
        self.assertIn("Строк: 2", report)
        self.assertIn("Слов: 4", report)
        self.assertIn("Уникальных слов: 2", report)
        self.assertIn("- привет: 2", report)

    def test_empty_text(self):
        report = analyze("")
        self.assertIn("Строк: 0", report)
        self.assertIn("Слов: 0", report)


if __name__ == "__main__":
    unittest.main()
