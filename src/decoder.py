COMMAND_FORMATS = {
    11: ("load_constant", 3, 11, 4),
    6: ("read_memory", 5, 4, 27),
    12: ("write_memory", 5, 4, 27),
    24: ("divide", 2, 4, 4),
}

OPCODE_BITS = 5
OPCODE_MASK = (1 << OPCODE_BITS) - 1


def decode_command(
    data: bytes,
    offset: int = 0,
) -> tuple[dict, int]:
    """Декодирует одну команду и возвращает следующую позицию."""
    if offset < 0 or offset >= len(data):
        raise ValueError("Некорректная позиция команды.")

    opcode = data[offset] & OPCODE_MASK
    format_spec = COMMAND_FORMATS.get(opcode)

    if format_spec is None:
        raise ValueError(f"Неизвестный код операции: {opcode}")

    name, byte_size, b_bits, c_bits = format_spec

    if offset + byte_size > len(data):
        raise ValueError("Недостаточно байтов для декодирования команды.")

    value = int.from_bytes(
        data[offset:offset + byte_size],
        byteorder="little",
    )

    b_mask = (1 << b_bits) - 1
    c_mask = (1 << c_bits) - 1

    command = {
        "command": name,
        "A": opcode,
        "B": (value >> OPCODE_BITS) & b_mask,
        "C": (value >> (OPCODE_BITS + b_bits)) & c_mask,
    }

    return command, offset + byte_size


def decode_program(data: bytes) -> list[dict]:
    """Декодирует последовательность машинных команд."""
    program = []
    offset = 0

    while offset < len(data):
        command, offset = decode_command(data, offset)
        program.append(command)

    return program
