import os
from adventofcode.year_2020.day_18_2020 import part_one, part_two


DIR_NAME, _ = os.path.split(os.path.abspath(__file__))


def test_part_one():
    assert part_one(f"{DIR_NAME}/inputs/day_18.txt") == 26457


def test_part_two():
    assert part_two(f"{DIR_NAME}/inputs/day_18.txt") == 694173
