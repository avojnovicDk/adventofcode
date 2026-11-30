import os
from adventofcode.year_2021.day_01_2021 import part_one, part_two


DIR_NAME, _ = os.path.split(os.path.abspath(__file__))


def test_part_one():
    assert part_one(f"{DIR_NAME}/inputs/day_01.txt") == 7


def test_part_two():
    assert part_two(f"{DIR_NAME}/inputs/day_01.txt") == 5
