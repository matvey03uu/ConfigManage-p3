import csv
from pathlib import Path

from memory import MAX_MEMORY_ADDRESS, Memory


def write_memory_dump(
    memory: Memory,
    output_path: str,
    start_address: int,
    end_address: int,
) -> None:
    """Сохраняет указанный диапазон памяти в CSV-файл."""
    if not 0 <= start_address <= MAX_MEMORY_ADDRESS:
        raise ValueError("Начальный адрес памяти вне диапазона.")

    if not 0 <= end_address <= MAX_MEMORY_ADDRESS:
        raise ValueError("Конечный адрес памяти вне диапазона.")

    if start_address > end_address:
        raise ValueError("Начальный адрес больше конечного.")

    with Path(output_path).open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["address", "value"])

        for address in range(start_address, end_address + 1):
            writer.writerow([address, memory.read_memory(address)])
