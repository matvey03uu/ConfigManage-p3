
import unittest

from memory import Memory, REGISTER_COUNT, MAX_MEMORY_ADDRESS


class TestMemory(unittest.TestCase):
    """Тесты модели памяти виртуальной машины."""

    def set_up(self):
        """Создаёт новую модель памяти перед каждым тестом."""
        self.memory = Memory()

    def test_registers_initialized_with_zeros(self):
        self.set_up()
        self.assertEqual(
            self.memory.registers,
            [0] * REGISTER_COUNT,
        )

    def test_read_register(self):
        self.set_up()
        self.memory.write_register(5, 123)

        self.assertEqual(self.memory.read_register(5), 123)

    def test_write_register(self):
        self.set_up()
        self.memory.write_register(3, 42)

        self.assertEqual(self.memory.registers[3], 42)

    def test_read_empty_memory(self):
        self.set_up()
        self.assertEqual(self.memory.read_memory(100), 0)

    def test_write_and_read_memory(self):
        self.set_up()
        self.memory.write_memory(100, 55)

        self.assertEqual(self.memory.read_memory(100), 55)

    def test_write_memory_overwrites_value(self):
        self.set_up()
        self.memory.write_memory(100, 10)
        self.memory.write_memory(100, 20)

        self.assertEqual(self.memory.read_memory(100), 20)

    def test_registers_and_memory_are_separate(self):
        self.set_up()
        self.memory.write_register(5, 100)
        self.memory.write_memory(5, 200)

        self.assertEqual(self.memory.read_register(5), 100)
        self.assertEqual(self.memory.read_memory(5), 200)

    def test_invalid_register_address(self):
        self.set_up()
        invalid_addresses = [-1, REGISTER_COUNT, 1.5, "1"]

        for address in invalid_addresses:
            with self.subTest(address=address):
                with self.assertRaises(ValueError):
                    self.memory.read_register(address)

    def test_invalid_memory_address(self):
        self.set_up()
        invalid_addresses = [-1, MAX_MEMORY_ADDRESS + 1, 1.5, "1"]

        for address in invalid_addresses:
            with self.subTest(address=address):
                with self.assertRaises(ValueError):
                    self.memory.read_memory(address)

    def test_invalid_register_value(self):
        self.set_up()
        with self.assertRaises(ValueError):
            self.memory.write_register(0, "value")

    def test_invalid_memory_value(self):
        self.set_up()
        with self.assertRaises(ValueError):
            self.memory.write_memory(0, "value")

    def test_boundary_register_addresses(self):
        self.set_up()
        self.memory.write_register(0, 10)
        self.memory.write_register(REGISTER_COUNT - 1, 20)

        self.assertEqual(self.memory.read_register(0), 10)
        self.assertEqual(
            self.memory.read_register(REGISTER_COUNT - 1),
            20,
        )

    def test_boundary_memory_addresses(self):
        self.set_up()
        self.memory.write_memory(0, 10)
        self.memory.write_memory(MAX_MEMORY_ADDRESS, 20)

        self.assertEqual(self.memory.read_memory(0), 10)
        self.assertEqual(
            self.memory.read_memory(MAX_MEMORY_ADDRESS),
            20,
        )


if __name__ == "__main__":
    unittest.main()
