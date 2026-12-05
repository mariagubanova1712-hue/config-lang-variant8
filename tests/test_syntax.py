"""Тесты грамматики: что принимается и что отклоняется."""

import unittest

from lark.exceptions import UnexpectedInput

from syntax import parse

VALID = (
    "",
    "var A = 0;",
    "var A = -17; var B = +5;",
    "var _x1 = [[строка с пробелами]];",
    "var A = [[]];",
    "var A = ();",
    "var A = (1, [[a]], (2, (3)));",
    "var A = 1; var B = ^{A};",
    "var A = 1; var B = (^{ A }, ^{A});",
    "#= комментарий\nна две строки =#\nvar A = 1;",
    "var A = (1, #= внутри массива =# 2);",
)

INVALID = (
    "var A = 007;",
    "var A = 1.5;",
    "var a = 1;",
    "var A = 1",
    "varA = 1;",
    "var A = (1,);",
    "var A = (1 2);",
    "var A = (1, 2;",
    "var A = [[нет конца];",
    "#= нет конца",
    "var A = ^{1};",
    "1;",
)


class SyntaxTest(unittest.TestCase):
    """Проверка всех конструкций языка."""

    def test_valid_programs(self):
        """Корректные программы разбираются."""
        for text in VALID:
            with self.subTest(text=text):
                parse(text)

    def test_invalid_programs(self):
        """Некорректные программы отклоняются."""
        for text in INVALID:
            with self.subTest(text=text):
                with self.assertRaises(UnexpectedInput):
                    parse(text)


if __name__ == "__main__":
    unittest.main()
