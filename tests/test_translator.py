"""Тесты вычисления значений и констант."""

import unittest

from errors import ConfigError
from translator import translate


class TranslatorTest(unittest.TestCase):
    """Проверка перевода каждой конструкции и их вложенности."""

    def test_numbers(self):
        """Числа со знаком и без него."""
        text = "var A = 0; var B = -17; var C = +5; var D = -0;"
        self.assertEqual(translate(text), {"A": 0, "B": -17, "C": 5, "D": 0})

    def test_strings(self):
        """Содержимое строки сохраняется без изменений."""
        text = "var A = [[]]; var B = [[#= не комментарий =#]];"
        self.assertEqual(
            translate(text), {"A": "", "B": "#= не комментарий =#"}
        )

    def test_multiline_string(self):
        """Строка может занимать несколько строк файла."""
        self.assertEqual(translate("var A = [[a\nb]];"), {"A": "a\nb"})

    def test_nested_arrays(self):
        """Массивы вкладываются друг в друга."""
        text = "var A = (1, (), ([[x]], (2)));"
        self.assertEqual(translate(text), {"A": [1, [], ["x", [2]]]})

    def test_constants(self):
        """Константа подставляется как значение и внутри массивов."""
        text = "var A = 1; var B = (^{A}, 2); var C = (^{B}, (^{A}));"
        self.assertEqual(
            translate(text), {"A": 1, "B": [1, 2], "C": [[1, 2], [1]]}
        )

    def test_comments(self):
        """Многострочные комментарии пропускаются."""
        text = "#= один =#\nvar A = (1, #= два\nтри =# 2); #= =#"
        self.assertEqual(translate(text), {"A": [1, 2]})

    def test_undefined_constant(self):
        """Обращение к неизвестной константе — ошибка."""
        with self.assertRaisesRegex(ConfigError, "не объявлена"):
            translate("var A = ^{B}; var B = 1;")

    def test_redeclared_constant(self):
        """Повторное объявление — ошибка."""
        with self.assertRaisesRegex(ConfigError, "уже объявлена"):
            translate("var A = 1; var A = 2;")


if __name__ == "__main__":
    unittest.main()
