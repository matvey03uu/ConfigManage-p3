import unittest

from encoder import encode_program
from interpreter import Interpreter


class TestInterpreter(unittest.TestCase):
    """Тесты интерпретатора виртуальной машины."""

    def test_empty_program(self):
        interpreter = Interpreter(b"")
        memory = interpreter.run()
        self.assertEqual(memory.registers, [0] * 16)

    def test_load_constant(self):
        program = [
            {
                "command": "load_constant",
                "A": 11,
                "B": 123,
                "C": 2,
            },
        ]
        interpreter = Interpreter(encode_program(program))
        memory = interpreter.run()
        self.assertEqual(memory.read_register(2), 123)

    def test_write_memory(self):
        program = [
            {
                "command": "load_constant",
                "A": 11,
                "B": 55,
                "C": 1,
            },
            {
                "command": "write_memory",
                "A": 12,
                "B": 1,
                "C": 100,
            },
        ]
        interpreter = Interpreter(encode_program(program))
        memory = interpreter.run()
        self.assertEqual(memory.read_memory(100), 55)

    def test_read_memory(self):
        program = [
            {
                "command": "load_constant",
                "A": 11,
                "B": 77,
                "C": 1,
            },
            {
                "command": "write_memory",
                "A": 12,
                "B": 1,
                "C": 100,
            },
            {
                "command": "read_memory",
                "A": 6,
                "B": 2,
                "C": 100,
            },
        ]
        interpreter = Interpreter(encode_program(program))
        memory = interpreter.run()
        self.assertEqual(memory.read_register(2), 77)

    def test_commands_execute_in_order(self):
        program = [
            {
                "command": "load_constant",
                "A": 11,
                "B": 25,
                "C": 0,
            },
            {
                "command": "write_memory",
                "A": 12,
                "B": 0,
                "C": 200,
            },
            {
                "command": "read_memory",
                "A": 6,
                "B": 3,
                "C": 200,
            },
        ]
        interpreter = Interpreter(encode_program(program))
        memory = interpreter.run()
        self.assertEqual(memory.read_register(3), 25)
        self.assertEqual(memory.read_memory(200), 25)

    def test_divide(self):
        program = [
            {
                "command": "load_constant",
                "A": 11,
                "B": 20,
                "C": 1,
            },
            {
                "command": "load_constant",
                "A": 11,
                "B": 4,
                "C": 2,
            },
            {
                "command": "divide",
                "A": 24,
                "B": 2,
                "C": 1,
            },
        ]
        machine_code = encode_program(program)
        interpreter = Interpreter(machine_code)

        memory = interpreter.run()

        self.assertEqual(memory.read_register(1), 5)

    def test_divide_by_zero(self):
        program = [
            {
                "command": "load_constant",
                "A": 11,
                "B": 20,
                "C": 1,
            },
            {
                "command": "divide",
                "A": 24,
                "B": 2,
                "C": 1,
            },
        ]
        machine_code = encode_program(program)
        interpreter = Interpreter(machine_code)

        with self.assertRaises(ZeroDivisionError):
            interpreter.run()

    def test_invalid_machine_code_type(self):
        with self.assertRaises(ValueError):
            Interpreter("invalid")


if __name__ == "__main__":
    unittest.main()
