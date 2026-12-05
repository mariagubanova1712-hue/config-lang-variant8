"""Вычисление констант и перевод дерева разбора в данные Python."""

from lark import Token

from errors import ConfigError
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


def translate(text):
    """Перевести текст программы в словарь 'имя: значение'.

    Исключения:
        ConfigError: константа не объявлена или объявлена повторно.
        lark.exceptions.UnexpectedInput: синтаксическая ошибка.
    """
    constants = {}
    for declaration in parse(text).children:
        name, node = declaration.children
        if name in constants:
            raise ConfigError(
                f"строка {name.line}, столбец {name.column}: "
                f"константа {name} уже объявлена"
            )
        constants[str(name)] = evaluate(node, constants)
    return constants
