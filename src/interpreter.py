from decoder import decode_command
from memory import Memory


class Interpreter:
    """Интерпретатор машинного кода виртуальной машины."""

    def __init__(self, machine_code: bytes):
        """Создаёт интерпретатор и модель памяти."""
        if not isinstance(machine_code, bytes):
            raise ValueError("Машинный код должен иметь тип bytes.")

        self.machine_code = machine_code
        self.memory = Memory()

    def run(self) -> Memory:
        """Выполняет программу и возвращает состояние памяти."""
        offset = 0

        while offset < len(self.machine_code):
            command, next_offset = decode_command(
                self.machine_code,
                offset,
            )
            self._execute_command(command)
            offset = next_offset

        return self.memory

    def _execute_command(self, command: dict) -> None:
        """Выполняет одну декодированную команду."""
        name = command["command"]
        register = command["B"]
        address = command["C"]

        if name == "load_constant":
            self.memory.write_register(address, register)
        elif name == "read_memory":
            value = self.memory.read_memory(address)
            self.memory.write_register(register, value)
        elif name == "write_memory":
            value = self.memory.read_register(register)
            self.memory.write_memory(address, value)
        elif name == "divide":
            dividend = self.memory.read_register(address)
            divisor = self.memory.read_register(register)

            if divisor == 0:
                raise ZeroDivisionError("Деление на ноль.")

            result = dividend // divisor
            self.memory.write_register(address, result)
        else:
            raise ValueError(f"Неизвестная команда: {name}")
