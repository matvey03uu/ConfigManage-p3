import unittest
from pathlib import Path
import sys

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src"),
)

from assembler import translate_command, translate_program


class TestAssembler(unittest.TestCase):
    """Тесты транслятора ассемблера."""

    def test_load_constant(self):
        """Проверяет загрузку константы."""
        command = {
            "command": "load_constant",
            "constant": 66,
            "register": 11,
        }
        expected = {
            "command": "load_constant",
            "A": 11,
            "B": 66,
            "C": 11,
        }
        self.assertEqual(translate_command(command), expected)

    def test_read_memory(self):
        """Проверяет чтение из памяти."""
        command = {
            "command": "read_memory",
            "address": 883,
            "register": 4,
        }
        expected = {
            "command": "read_memory",
            "A": 6,
            "B": 4,
            "C": 883,
        }
        self.assertEqual(translate_command(command), expected)

    def test_write_memory(self):
        """Проверяет запись в память."""
        command = {
            "command": "write_memory",
            "register": 9,
            "address": 344,
        }
        expected = {
            "command": "write_memory",
            "A": 12,
            "B": 9,
            "C": 344,
        }
        self.assertEqual(translate_command(command), expected)

    def test_divide(self):
        """Проверяет деление."""
        command = {
            "command": "divide",
            "first_register": 13,
            "second_register": 0,
        }
        expected = {
            "command": "divide",
            "A": 24,
            "B": 0,
            "C": 13,
        }
        self.assertEqual(translate_command(command), expected)

    def test_invalid_command(self):
        """Проверяет обработку неизвестной команды."""
        command = {"command": "unknown"}
        with self.assertRaises(ValueError):
            translate_command(command)

    def test_invalid_register(self):
        """Проверяет выход регистра за допустимый диапазон."""
        command = {
            "command": "load_constant",
            "constant": 66,
            "register": 16,
        }
        with self.assertRaises(ValueError):
            translate_command(command)

    def test_invalid_constant(self):
        """Проверяет выход константы за допустимый диапазон."""
        command = {
            "command": "load_constant",
            "constant": 2048,
            "register": 11,
        }
        with self.assertRaises(ValueError):
            translate_command(command)

    def test_invalid_program(self):
        """Проверяет отсутствие обязательного поля program."""
        with self.assertRaises(ValueError):
            translate_program({"commands": []})


if __name__ == "__main__":
    unittest.main()
