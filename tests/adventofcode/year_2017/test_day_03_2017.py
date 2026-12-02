import os
from adventofcode.year_2017.day_03_2017 import part_one, part_two


DIR_NAME, _ = os.path.split(os.path.abspath(__file__))


def test_part_one():
    assert part_one(f"{DIR_NAME}/inputs/day_03.txt") == 31


def test_part_two():
    assert part_two(f"{DIR_NAME}/inputs/day_03.txt") == 1968
