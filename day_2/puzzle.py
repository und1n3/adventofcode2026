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
    """
    r-red, o-orange, y-yellow, g-green, b-blue, v-violet
    repeating pattern : roygbv
    Given the instruction, calculate the distance to complete the instructions
    """
    pattern = "roygbv"
    distance = 0
    position = 0  # index of the pattern
    for instr in instructions:
        idx_instr = pattern.index(instr)
        if idx_instr == position:
            distance += len(pattern)
        elif idx_instr > position:
            distance += idx_instr - position
        else:
            distance += len(pattern) - position + idx_instr
        position = idx_instr
    return distance


def get_furthest_letter(letter_position, available_letters, pattern) -> str:
    ordered_pattern = pattern[letter_position + 1 :] + pattern[: letter_position + 1]
    print("ordered", ordered_pattern)
    for l in ordered_pattern[::-1]:
        if l in available_letters:
            print("found", l)
            return l


def puzzle_2(letter="r", pattern="roygbv", instructions: list[str] = []) -> int:
    """
    We have to rearrange the instructions to get the maximum distance.
    """
    available_letters = Counter(instructions)
    distance = 0

    while available_letters:
        position = pattern.index(letter)

        next_letter = get_furthest_letter(position, available_letters.keys(), pattern)
        idx_next_letter = pattern.index(next_letter)
        print(
            f"letter {letter} next  letter {next_letter} available {available_letters.keys()}"
        )
        if idx_next_letter == position:
            distance += len(pattern)
        elif idx_next_letter > position:
            distance += idx_next_letter - position
        else:
            distance += len(pattern) - position + idx_next_letter

        distance += (available_letters[next_letter] - 1) * len(pattern)

        letter = next_letter
        available_letters.pop(next_letter)

    return distance


def run(filename: str) -> tuple[int, int]:
    input_list = load_input(filename)
    return puzzle_1(input_list), puzzle_2(input_list)


print(run("sample.txt"))
print(run("input.txt"))
