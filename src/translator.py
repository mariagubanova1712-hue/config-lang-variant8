"""Вычисление констант и перевод дерева разбора в данные Python."""

from lark import Token
from lark.exceptions import UnexpectedInput

from errors import ConfigError, syntax_error
from syntax import parse


def evaluate(node, constants):
    """Вычислить значение узла дерева разбора.

    Аргументы:
        node: лексема (число, строка) или поддерево (массив, константа).
        constants: уже объявленные константы.

    Возвращает:
        int, str или list.
    """
    if isinstance(node, Token):
        if node.type == "NUMBER":
            return int(node)
        return node[len("[["):-len("]]")]
    if node.data == "array":
        return [evaluate(child, constants) for child in node.children]
    return lookup(node.children[0], constants)


def lookup(name, constants):
    """Вернуть значение объявленной ранее константы."""
    if name not in constants:
        raise ConfigError(
            f"строка {name.line}, столбец {name.column}: "
            f"константа {name} не объявлена"
        )
    return constants[name]


def parse_checked(text):
    """Разобрать текст, заменив ошибки Lark на ConfigError."""
    try:
        return parse(text)
    except UnexpectedInput as error:
        raise syntax_error(error, text) from error


def translate(text):
    """Перевести текст программы в словарь 'имя: значение'.

    Исключения:
        ConfigError: синтаксическая ошибка, константа не объявлена
            или объявлена повторно.
    """
    constants = {}
    for declaration in parse_checked(text).children:
        name, node = declaration.children
        if name in constants:
            raise ConfigError(
                f"строка {name.line}, столбец {name.column}: "
                f"константа {name} уже объявлена"
            )
        constants[str(name)] = evaluate(node, constants)
    return constants
