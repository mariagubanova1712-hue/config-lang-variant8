"""Ошибки трансляции и понятные сообщения о них."""

from lark.exceptions import UnexpectedCharacters, UnexpectedToken

EXPECTED_NAMES = {
    "_VAR": "'var'",
    "NAME": "имя",
    "NUMBER": "число",
    "STRING": "строка",
    "_CONST_OPEN": "'^{'",
    "_CONST_CLOSE": "'}'",
    "EQUAL": "'='",
    "SEMICOLON": "';'",
    "COMMA": "','",
    "LPAR": "'('",
    "RPAR": "')'",
    "$END": "конец файла",
}

UNCLOSED = (("#=", "незакрытый комментарий"), ("[[", "незакрытая строка"))


class ConfigError(Exception):
    """Ошибка в тексте на учебном конфигурационном языке."""


def _reason(error, text):
    """Определить причину синтаксической ошибки."""
    if isinstance(error, UnexpectedCharacters):
        rest = text[error.pos_in_stream:]
        for opening, message in UNCLOSED:
            if rest.startswith(opening):
                return message
        return f"недопустимый символ {rest[0]!r}"
    if isinstance(error, UnexpectedToken) and error.token.type != "$END":
        return f"неожиданная лексема {str(error.token)!r}"
    return "неожиданный конец файла"


def _expected(error):
    """Перечислить, что ожидалось в месте ошибки."""
    if isinstance(error, UnexpectedCharacters):
        terminals = error.allowed
    else:
        terminals = error.accepts or error.expected
    names = [EXPECTED_NAMES.get(item) for item in terminals or ()]
    return ", ".join(sorted(name for name in names if name))


def syntax_error(error, text):
    """Превратить исключение Lark в ConfigError с позицией ошибки."""
    position = ""
    if isinstance(error, UnexpectedCharacters) or error.token.type != "$END":
        position = f"строка {error.line}, столбец {error.column}: "
    reason = _reason(error, text)
    message = position + reason
    expected = _expected(error)
    unclosed = reason in [name for _, name in UNCLOSED]
    if expected and not unclosed:
        message += f"; ожидалось: {expected}"
    return ConfigError(message)
