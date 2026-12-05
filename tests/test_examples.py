"""Тесты примеров из папки examples."""

import json
import unittest
from pathlib import Path

from config2json import convert

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


def load(name):
    """Перевести пример в JSON и прочитать результат."""
    text = (EXAMPLES / name).read_text(encoding="utf-8")
    return json.loads(convert(text))


class ExamplesTest(unittest.TestCase):
    """Примеры из двух предметных областей."""

    def test_web_server(self):
        """Конфигурация веб-сервера."""
        sites = load("web_server.conf")["Sites"]
        self.assertEqual(
            sites[0], ["example.com", [80, 443], "/var/log/web", 30]
        )
        self.assertEqual(sites[1][1], [8080])

    def test_game_level(self):
        """Конфигурация уровня игры."""
        level = load("game_level.conf")["Level"]
        self.assertEqual(level[0], "Подземелье")
        self.assertEqual(level[2][1], ["призрак", 60, [-3, 0]])
        self.assertEqual(level[3], [])


if __name__ == "__main__":
    unittest.main()
