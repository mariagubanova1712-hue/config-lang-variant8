"""Тесты сообщений об ошибках и командной строки."""

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from config2json import main
from errors import ConfigError
from translator import translate

CASES = (
    ("var A = 007;", "строка 1, столбец 10"),
    ("var A = 1\nvar B = 2;", "строка 2, столбец 1.*';'"),
    ("var a = 1;", "недопустимый символ 'a'.*имя"),
    ("var A = 1", "неожиданный конец файла.*';'"),
    ("var A = (1,);", r"неожиданная лексема '\)'"),
    ("#= нет конца", "незакрытый комментарий"),
    ("var A = [[нет конца;", "незакрытая строка"),
)


def run_cli(source):
    """Запустить инструмент на тексте; вернуть код, stdout и stderr."""
    output, errors = io.StringIO(), io.StringIO()
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "input.conf"
        path.write_text(source, encoding="utf-8")
        with contextlib.redirect_stdout(output):
            with contextlib.redirect_stderr(errors):
                code = main(["--input", str(path)])
    return code, output.getvalue(), errors.getvalue()


class ErrorTest(unittest.TestCase):
    """Проверка диагностики."""

    def test_messages(self):
        """В сообщении есть причина и позиция."""
        for text, pattern in CASES:
            with self.subTest(text=text):
                with self.assertRaisesRegex(ConfigError, pattern):
                    translate(text)

    def test_expected_list_is_precise(self):
        """Перечисляется только то, что действительно допустимо."""
        with self.assertRaisesRegex(ConfigError, "ожидалось: ';'$"):
            translate("var A = 1\nvar B = 2;")

    def test_cli_success(self):
        """JSON выводится в стандартный вывод."""
        code, output, errors = run_cli("var A = ([[ы]], 2);")
        self.assertEqual((code, errors), (0, ""))
        self.assertEqual(json.loads(output), {"A": ["ы", 2]})

    def test_cli_failure(self):
        """При ошибке stdout пуст, а код завершения равен 1."""
        code, output, errors = run_cli("var A = ;")
        self.assertEqual((code, output), (1, ""))
        self.assertIn("Ошибка", errors)

    def test_deep_nesting(self):
        """Слишком глубокая вложенность не роняет инструмент."""
        depth = 20000
        code, _, errors = run_cli(f"var A = {'(' * depth}{')' * depth};")
        self.assertEqual(code, 1)
        self.assertIn("вложенность", errors)


if __name__ == "__main__":
    unittest.main()
