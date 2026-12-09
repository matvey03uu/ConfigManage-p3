import unittest
from pathlib import Path

from assembler import assemble
from encoder import encode_program
from interpreter import Interpreter


class TestArrayCopy(unittest.TestCase):
    """Проверяет копирование массива средствами УВМ."""

    def test_copy_array(self):
        program_path = Path(__file__).with_name("test_copy.yaml")
        program = assemble(str(program_path))
        machine_code = encode_program(program)

        interpreter = Interpreter(machine_code)
        memory = interpreter.run()

        source = [
            memory.read_memory(address)
            for address in range(100, 103)
        ]
        destination = [
            memory.read_memory(address)
            for address in range(200, 203)
        ]

        self.assertEqual(source, [10, 20, 30])
        self.assertEqual(destination, source)


if __name__ == "__main__":
    unittest.main()
