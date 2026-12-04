from itertools import cycle, product
from textwrap import wrap

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path


def _get_instructions_count(line: str):
    for r in range(1, len(line) + 1):
        for instruction in product('roygbv', repeat=r):
            if all(a==b for a, b in zip(line, cycle(''.join(instruction))) if a != '?'):
                return r


@register_solution(2026, 4, 1)
def part_one(input_file_path: str):
    return sum(
        _get_instructions_count(line.strip())
        for line in open(input_file_path).readlines()
    )


@register_solution(2026, 4, 2)
def part_two(input_file_path: str):
    barcode = ''.join(l.strip() for l in open(input_file_path).readlines())
    for length in range(1, len(barcode) + 1):
        if all(len((set(x) - {'?'})) <= 1 for x in zip(*wrap(barcode, length))):
            return length


if __name__ == '__main__':
    input_file_path = get_input_file_path(2026, 4)
    part_one(input_file_path)
    part_two(input_file_path)
