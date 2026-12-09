from assembler import assemble
from config import parse_arguments


def main() -> None:
    """Запускает ассемблер."""
    arguments = parse_arguments()
    program = assemble(arguments.input)

    if arguments.test_mode:
        for command in program:
            print(
                f"Команда: {command['command']}, "
                f"A: {command['A']}, "
                f"B: {command['B']}, "
                f"C: {command['C']}"
            )


if __name__ == "__main__":
    main()
