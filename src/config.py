import argparse


def parse_arguments() -> argparse.Namespace:
    """Обрабатывает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Ассемблер учебной виртуальной машины."
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Путь к исходному YAML-файлу.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Путь к выходному файлу.",
    )
    parser.add_argument(
        "--test-mode",
        action="store_true",
        help="Вывод промежуточного представления команд.",
    )

    return parser.parse_args()
