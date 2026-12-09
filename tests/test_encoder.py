
import unittest
from pathlib import Path
import sys

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src"),
)

from encoder import encode_command, encode_program


class TestEncoder(unittest.TestCase):
    """Тесты кодирования команд в машинное представление."""

    def test_load_constant(self):
        """Проверяет кодирование загрузки константы."""
        command = {
            "command": "load_constant",
            "A": 11,
            "B": 66,
            "C": 11,
        }
        self.assertEqual(
            encode_command(command),
            bytes.fromhex("4B 08 0B"),
        )

    def test_read_memory(self):
        """Проверяет кодирование чтения из памяти."""
        command = {
            "command": "read_memory",
            "A": 6,
            "B": 4,
            "C": 883,
        }
        self.assertEqual(
            encode_command(command),
            bytes.fromhex("86 E6 06 00 00"),
        )

    def test_write_memory(self):
        """Проверяет кодирование записи в память."""
        command = {
            "command": "write_memory",
            "A": 12,
            "B": 9,
            "C": 344,
        }
        self.assertEqual(
            encode_command(command),
            bytes.fromhex("2C B1 02 00 00"),
        )

    def test_divide(self):
        """Проверяет кодирование деления."""
        command = {
            "command": "divide",
            "A": 24,
            "B": 0,
            "C": 13,
        }
        self.assertEqual(
            encode_command(command),
            bytes.fromhex("18 1A"),
        )

    def test_encode_program(self):
        """Проверяет кодирование всей программы."""
        program = [
            {"command": "load_constant", "A": 11, "B": 66, "C": 11},
            {"command": "read_memory", "A": 6, "B": 4, "C": 883},
            {"command": "write_memory", "A": 12, "B": 9, "C": 344},
            {"command": "divide", "A": 24, "B": 0, "C": 13},
        ]
        expected = bytes.fromhex(
            "4B 08 0B 86 E6 06 00 00 "
            "2C B1 02 00 00 18 1A"
        )
        self.assertEqual(encode_program(program), expected)


if __name__ == "__main__":
    unittest.main()
