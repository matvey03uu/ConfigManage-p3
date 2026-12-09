from pathlib import Path

import yaml

from commands import validate_command


COMMAND_CODES = {
    "load_constant": 11,
    "read_memory": 6,
    "write_memory": 12,
    "divide": 24,
}


def load_yaml(path: str) -> dict:
    """Загружает YAML-файл с исходной программой."""
    try:
        with Path(path).open(encoding="utf-8") as file:
            data = yaml.safe_load(file)
    except OSError as error:
        message = f"Не удалось открыть файл: {path}"
        raise ValueError(message) from error
    except yaml.YAMLError as error:
        raise ValueError("Ошибка формата YAML.") from error

    if not isinstance(data, dict):
        message = "Программа должна быть YAML-словарём."
        raise ValueError(message)

    return data


def translate_command(command: dict) -> dict:
    """Преобразует команду в промежуточное представление."""
    validate_command(command)

    name = command["command"]
    code = COMMAND_CODES[name]

    if name == "load_constant":
        field_b = command["constant"]
        field_c = command["register"]
    elif name in ("read_memory", "write_memory"):
        field_b = command["register"]
        field_c = command["address"]
    else:
        field_b = command["second_register"]
        field_c = command["first_register"]

    return {
        "command": name,
        "A": code,
        "B": field_b,
        "C": field_c,
    }


def translate_program(data: dict) -> list[dict]:
    """Преобразует всю YAML-программу во внутреннее представление."""
    if set(data) != {"program"}:
        message = "Программа должна содержать поле program."
        raise ValueError(message)

    commands = data["program"]
    if not isinstance(commands, list):
        message = "Поле program должно содержать список команд."
        raise ValueError(message)

    result = []
    for command in commands:
        if not isinstance(command, dict):
            message = "Каждая команда должна быть словарём."
            raise ValueError(message)
        result.append(translate_command(command))

    return result


def assemble(path: str) -> list[dict]:
    """Загружает и транслирует исходную YAML-программу."""
    data = load_yaml(path)
    return translate_program(data)
