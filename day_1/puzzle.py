import math
from collections import Counter
from pathlib import Path


def load_input(filepath: str) -> list[int]:
    path = Path(filepath)
    with path.open("r", encoding="utf-8") as file:
        return [int(line.strip()) for line in file]


def id_counter(input_list: list[int], reverse_order: bool = True) -> int:
    counts = Counter(input_list)
    if len(counts) < 3:
        raise ValueError(f"Expected at least 3 distinct IDs, got {len(counts)}")
    ranked = sorted(counts.items(), key=lambda item: item[1], reverse=reverse_order)
    top_3 = [value for value, _ in ranked[:3]]
    return math.prod(top_3)


def puzzle_1(input_list: list[int]) -> int:
    """identify 3 most common numbers"""
    return id_counter(input_list, reverse_order=True)


def puzzle_2(input_list: list[int]) -> int:
    """identify 3 least common numbers"""
    return id_counter(input_list, reverse_order=False)


def run(filename: str) -> tuple[int, int]:
    input_list = load_input(filename)
    return puzzle_1(input_list), puzzle_2(input_list)


print(run("sample_1.txt"))
print(run("input_1.txt"))
