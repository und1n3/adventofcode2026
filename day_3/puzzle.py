from collections import Counter
from pathlib import Path


def load_input(filepath: str) -> list[list[int]]:
    path = Path(filepath)
    input_file = []
    with path.open("r", encoding="utf-8") as file:
        for line in file:
            input_file.append([1 if element == "#" else 0 for element in line.strip()])
    return input_file


def puzzle_1(map_: list[list[int]]) -> int:
    """Count squares"""
    squares = 0
    rows, columns = len(map_), len(map_[0])
    for r in range(rows):
        for c in range(columns):
            top_left = map_[r][c]
            if top_left == 1:
                # Lets look for oposite corner, bottom right
                for r1 in range(r + 1, rows):
                    for c1 in range(c + 1, columns):
                        bottom_right = map_[r1][c1]
                        if bottom_right == 1:
                            # check existing square
                            bottom_left = map_[r1][c]
                            top_right = map_[r][c1]
                            if (
                                bottom_left == 1
                                and top_right == 1
                                and (r1 - r) == (c1 - c)
                            ):
                                # print(
                                #     f"tl ({r},{c}) - tr ({r},{c1}) - bl ({r1},{c}) - br ({r1},{c1})"
                                # )
                                squares += 1
    return squares


def puzzle_2(map_: list[list[int]]) -> int:
    """ """
    squares = 0
    rows, columns = len(map_), len(map_[0])
    for r in range(rows):
        for c in range(columns):
            top_left = map_[r][c]
            if top_left == 1:
                # Lets look for next top right corner
                for r1 in range(r, rows):
                    for c1 in range(c + 1, columns):
                        top_right = map_[r1][c1]
                        # As we are sweeping only look to lower rows
                        if top_right == 1:
                            # print(f"tl ({r},{c}) - tr ({r1},{c1})")
                            to_the_bottom = r1 - r
                            to_the_right = c1 - c

                            bl_r, bl_c = r + to_the_right, c - to_the_bottom
                            br_r, br_c = r1 + to_the_right, c1 - to_the_bottom
                            # print(
                            #     f" POSSIBILITY tl ({r},{c}) - tr ({r1},{c1}) - bl ({bl_r},{bl_c}) - br ({br_r},{br_c})"
                            # )
                            if (
                                bl_r >= 0
                                and bl_c >= 0
                                and br_r < rows
                                and br_c < columns
                            ):
                                bottom_left = map_[bl_r][bl_c]
                                bottom_right = map_[br_r][br_c]
                                if bottom_left == 1 and bottom_right == 1:
                                    # print(
                                    #     f"tl ({r},{c}) - tr ({r1},{c1}) - bl ({bl_r},{bl_c}) - br ({br_r},{br_c})"
                                    # )
                                    squares += 1
    return squares


def run(filename: str) -> tuple[int, int]:
    input_list = load_input(filename)
    return puzzle_1(input_list), puzzle_2(input_list)


print(run("sample.txt"))
print(run("input.txt"))
