COMMAND_FORMATS = {
    "load_constant": (3, 5, 16),
    "read_memory": (5, 5, 9),
    "write_memory": (5, 5, 9),
    "divide": (2, 5, 9),
}


def encode_command(command: dict) -> bytes:
    """Преобразует одну команду в последовательность байтов."""
    name = command["command"]
    format_spec = COMMAND_FORMATS.get(name)

    if format_spec is None:
        raise ValueError(f"Неизвестная команда: {name}")

    byte_size, b_shift, c_shift = format_spec

    value = (
        command["A"]
        | (command["B"] << b_shift)
        | (command["C"] << c_shift)
    )

    return value.to_bytes(byte_size, byteorder="little")


def encode_program(program: list[dict]) -> bytes:
    """Преобразует всю программу в последовательность байтов."""
    machine_code = bytearray()

    for command in program:
        machine_code.extend(encode_command(command))

    return bytes(machine_code)
