"""Инструмент командной строки: учебный конфигурационный язык -> JSON."""

import argparse
import json
import sys
from pathlib import Path

from errors import ConfigError
from translator import translate


def build_arg_parser():
    """Описать аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Транслятор конфигурационного языка в JSON (вариант 8)"
    )
    parser.add_argument(
        "-i", "--input", type=Path, required=True, help="входной файл"
    )
    return parser


def convert(text):
    """Перевести текст программы в строку JSON."""
    return json.dumps(translate(text), ensure_ascii=False, indent=2)


def main(argv=None):
    """Запустить транслятор и вернуть код завершения."""
    args = build_arg_parser().parse_args(argv)
    try:
        output = convert(args.input.read_text(encoding="utf-8-sig"))
    except RecursionError:
        print("Ошибка: слишком большая вложенность", file=sys.stderr)
        return 1
    except (OSError, ValueError, ConfigError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
