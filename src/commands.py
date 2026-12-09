from dataclasses import dataclass

MIN_REGISTER = 0
MAX_REGISTER = 15
MIN_CONSTANT = 0
MAX_CONSTANT = 2047
MIN_ADDRESS = 0
MAX_ADDRESS = 134217727


@dataclass(frozen=True)
class Command:
    """Описание команды ассемблера."""

    name: str
    fields: tuple[str, ...]


COMMANDS = {
    "load_constant": Command(
        name="load_constant",
        fields=("constant", "register"),
    ),
    "read_memory": Command(
        name="read_memory",
        fields=("address", "register"),
    ),
    "write_memory": Command(
        name="write_memory",
        fields=("register", "address"),
    ),
    "divide": Command(
        name="divide",
        fields=("first_register", "second_register"),
    ),
}


def validate_integer(
    value: object,
    minimum: int,
    maximum: int,
    field_name: str,
) -> None:
    """Проверяет целочисленное значение и его диапазон."""
    if type(value) is not int:
        raise ValueError(f"Поле {field_name} должно быть целым числом.")
    if not minimum <= value <= maximum:
        raise ValueError(
            f"Поле {field_name} должно быть от {minimum} до {maximum}."
        )


def validate_command(command: dict) -> None:
    """Проверяет название команды, её поля и значения."""
    name = command.get("command")
    if name not in COMMANDS:
        raise ValueError(f"Неизвестная команда: {name}")

    expected_fields = {"command", *COMMANDS[name].fields}
    if set(command) != expected_fields:
        raise ValueError(f"Некорректные поля команды {name}.")

    for field in COMMANDS[name].fields:
        value = command[field]

        if field in ("register", "first_register", "second_register"):
            validate_integer(
                value, MIN_REGISTER, MAX_REGISTER, field
            )
        elif field == "constant":
            validate_integer(
                value, MIN_CONSTANT, MAX_CONSTANT, field
            )
        elif field == "address":
            validate_integer(
                value, MIN_ADDRESS, MAX_ADDRESS, field
            )
