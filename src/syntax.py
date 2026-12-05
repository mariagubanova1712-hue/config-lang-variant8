"""Синтаксический разбор учебного конфигурационного языка (Lark)."""

from pathlib import Path

from lark import Lark

GRAMMAR_PATH = Path(__file__).with_name("grammar.lark")

PARSER = Lark(GRAMMAR_PATH.read_text(encoding="utf-8"), parser="lalr")


def parse(text):
    """Построить дерево разбора.

    Исключения:
        lark.exceptions.UnexpectedInput: синтаксическая ошибка.
    """
    return PARSER.parse(text)
