from collections import Counter
from pathlib import Path


def load_input(filepath: str) -> list[str]:
    path = Path(filepath)
    input_file = []
    with path.open("r", encoding="utf-8") as file:
        for line in file:
            input_file.extend(list(line.strip()))
    return input_file


def puzzle_1(instructions: list[str]) -> int:
    """ """
    ...


def puzzle_2() -> int:
    """ """
    ...


def run(filename: str) -> tuple[int, int]:
    input_list = load_input(filename)
    return puzzle_1(input_list), puzzle_2(input_list)


print(run("sample.txt"))
print(run("input.txt"))
