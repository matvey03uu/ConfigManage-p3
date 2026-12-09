
import csv
import tempfile
import unittest
from pathlib import Path

from memory import Memory
from memory_dump import write_memory_dump


class TestMemoryDump(unittest.TestCase):
    """Тесты сохранения дампа памяти в CSV."""

    def set_up(self):
        """Создаёт модель памяти для тестирования."""
        self.memory = Memory()
        self.memory.write_memory(100, 10)
        self.memory.write_memory(101, 20)
        self.memory.write_memory(102, 30)

    def test_write_memory_dump(self):
        self.set_up()
        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "dump.csv"

            write_memory_dump(
                self.memory,
                str(output_path),
                100,
                103,
            )

            with output_path.open(
                "r",
                newline="",
                encoding="utf-8",
            ) as file:
                rows = list(csv.reader(file))

        self.assertEqual(
            rows,
            [
                ["address", "value"],
                ["100", "10"],
                ["101", "20"],
                ["102", "30"],
                ["103", "0"],
            ],
        )

    def test_invalid_address_range(self):
        self.set_up()
        invalid_ranges = [
            (-1, 10),
            (0, -1),
            (10, 5),
        ]

        for start, end in invalid_ranges:
            with self.subTest(start=start, end=end):
                with self.assertRaises(ValueError):
                    write_memory_dump(
                        self.memory,
                        "dump.csv",
                        start,
                        end,
                    )


if __name__ == "__main__":
    unittest.main()
