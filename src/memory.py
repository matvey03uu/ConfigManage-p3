
REGISTER_COUNT = 16
MAX_MEMORY_ADDRESS = (1 << 27) - 1


class Memory:
    """Модель регистров и памяти данных виртуальной машины."""

    def __init__(self):
        """Создаёт регистры и пустую память данных."""
        self.registers = [0] * REGISTER_COUNT
        self.data = {}

    def _validate_register(self, address: int) -> None:
        """Проверяет адрес регистра."""
        if type(address) is not int:
            raise ValueError("Адрес регистра должен быть целым числом.")

        if not 0 <= address < REGISTER_COUNT:
            raise ValueError("Недопустимый адрес регистра.")

    def _validate_memory_address(self, address: int) -> None:
        """Проверяет адрес ячейки памяти."""
        if type(address) is not int:
            raise ValueError("Адрес памяти должен быть целым числом.")

        if not 0 <= address <= MAX_MEMORY_ADDRESS:
            raise ValueError("Недопустимый адрес памяти.")

    def read_register(self, address: int) -> int:
        """Возвращает значение регистра."""
        self._validate_register(address)
        return self.registers[address]

    def write_register(self, address: int, value: int) -> None:
        """Записывает значение в регистр."""
        self._validate_register(address)

        if type(value) is not int:
            raise ValueError("Значение регистра должно быть целым числом.")

        self.registers[address] = value

    def read_memory(self, address: int) -> int:
        """Возвращает значение ячейки памяти."""
        self._validate_memory_address(address)
        return self.data.get(address, 0)

    def write_memory(self, address: int, value: int) -> None:
        """Записывает значение в ячейку памяти."""
        self._validate_memory_address(address)

        if type(value) is not int:
            raise ValueError("Значение памяти должно быть целым числом.")

        self.data[address] = value
