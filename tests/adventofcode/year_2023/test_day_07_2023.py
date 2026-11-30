import os
from adventofcode.year_2023.day_07_2023 import part_one, part_two


DIR_NAME, _ = os.path.split(os.path.abspath(__file__))


def test_part_one():
    assert part_one(f"{DIR_NAME}/inputs/day_07.txt") == 6440


def test_part_two():
    assert part_two(f"{DIR_NAME}/inputs/day_07.txt") == 5905
