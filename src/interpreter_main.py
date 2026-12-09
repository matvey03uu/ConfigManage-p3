from pathlib import Path

from interpreter import Interpreter
from interpreter_config import parse_arguments
from memory_dump import write_memory_dump


def main() -> None:
    """Запускает интерпретатор и сохраняет дамп памяти."""
    arguments = parse_arguments()

    input_path = Path(arguments.input)
    if not input_path.is_file():
        raise FileNotFoundError(
            f"Бинарный файл не найден: {input_path}"
        )

    machine_code = input_path.read_bytes()
    interpreter = Interpreter(machine_code)
    memory = interpreter.run()

    write_memory_dump(
        memory,
        arguments.output,
        arguments.start_address,
        arguments.end_address,
    )

    print(f"Дамп памяти сохранён: {arguments.output}")


if __name__ == "__main__":
    main()
