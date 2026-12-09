import unittest

from decoder import decode_command, decode_program


class TestDecodeCommand(unittest.TestCase):
    """Тесты декодирования отдельных команд."""

    def test_decode_load_constant(self):
        data = bytes.fromhex("4B 08 0B")

        command, next_offset = decode_command(data)

        self.assertEqual(
            command,
            {
                "command": "load_constant",
                "A": 11,
                "B": 66,
                "C": 11,
            },
        )
        self.assertEqual(next_offset, 3)

    def test_decode_read_memory(self):
        data = bytes.fromhex("86 E6 06 00 00")

        command, next_offset = decode_command(data)

        self.assertEqual(
            command,
            {
                "command": "read_memory",
                "A": 6,
                "B": 4,
                "C": 883,
            },
        )
        self.assertEqual(next_offset, 5)

    def test_decode_write_memory(self):
        data = bytes.fromhex("2C B1 02 00 00")

        command, next_offset = decode_command(data)

        self.assertEqual(
            command,
            {
                "command": "write_memory",
                "A": 12,
                "B": 9,
                "C": 344,
            },
        )
        self.assertEqual(next_offset, 5)

    def test_decode_divide(self):
        data = bytes.fromhex("18 1A")

        command, next_offset = decode_command(data)

        self.assertEqual(
            command,
            {
                "command": "divide",
                "A": 24,
                "B": 0,
                "C": 13,
            },
        )
        self.assertEqual(next_offset, 2)

    def test_decode_invalid_offset(self):
        with self.assertRaises(ValueError):
            decode_command(b"\x4B\x08\x0B", 3)

    def test_decode_unknown_command(self):
        with self.assertRaises(ValueError):
            decode_command(b"\x00")


class TestDecodeProgram(unittest.TestCase):
    """Тесты декодирования последовательности команд."""

    def test_decode_complete_program(self):
        data = bytes.fromhex(
            "4B 08 0B "
            "86 E6 06 00 00 "
            "2C B1 02 00 00 "
            "18 1A"
        )

        program = decode_program(data)

        self.assertEqual(
            program,
            [
                {
                    "command": "load_constant",
                    "A": 11,
                    "B": 66,
                    "C": 11,
                },
                {
                    "command": "read_memory",
                    "A": 6,
                    "B": 4,
                    "C": 883,
                },
                {
                    "command": "write_memory",
                    "A": 12,
                    "B": 9,
                    "C": 344,
                },
                {
                    "command": "divide",
                    "A": 24,
                    "B": 0,
                    "C": 13,
                },
            ],
        )

    def test_decode_empty_program(self):
        self.assertEqual(decode_program(b""), [])

    def test_decode_incomplete_program(self):
        data = bytes.fromhex("4B 08")

        with self.assertRaises(ValueError):
            decode_program(data)


if __name__ == "__main__":
    unittest.main()
