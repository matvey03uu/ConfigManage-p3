from pathlib import Path

from assembler import assemble
from config import parse_arguments
from encoder import encode_program


def format_bytes(data: bytes) -> str:
    """Форматирует последовательность байтов для вывода."""
    return ", ".join(f"0x{byte:02X}" for byte in data)


def main() -> None:
    """Запускает ассемблер и сохраняет машинный код."""
    arguments = parse_arguments()
    program = assemble(arguments.input)
    machine_code = encode_program(program)

    output_path = Path(arguments.output)
    output_path.write_bytes(machine_code)

    print(f"Размер выходного файла: {output_path.stat().st_size} байт")

    if arguments.test_mode:
        print(format_bytes(machine_code))


if __name__ == "__main__":
    main()
