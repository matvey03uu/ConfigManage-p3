import argparse


def parse_arguments():
    """Разбирает аргументы командной строки интерпретатора."""
    parser = argparse.ArgumentParser(
        description="Интерпретатор учебной виртуальной машины.",
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Путь к бинарному файлу программы.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Путь для сохранения CSV-дампа памяти.",
    )
    parser.add_argument(
        "--start-address",
        type=int,
        required=True,
        help="Начальный адрес памяти для дампа.",
    )
    parser.add_argument(
        "--end-address",
        type=int,
        required=True,
        help="Конечный адрес памяти для дампа.",
    )
    return parser.parse_args()
