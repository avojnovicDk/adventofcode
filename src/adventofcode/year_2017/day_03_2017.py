from collections import defaultdict
from itertools import count
from re import S

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path


def spiral_out_keep_going():
    yield (step := 0)
    for circle in count(1):
        for dir in (1, 1j):
            for _ in range(circle):
                yield (step := step + dir * (1 if circle % 2 else -1))


@register_solution(2017, 3, 1)
def part_one(input_file_path: str):
    step = next((x for i, x in enumerate(spiral_out_keep_going()) if i == int(open(input_file_path).read()) - 1))
    return int(abs(step.real) + abs(step.imag))


@register_solution(2017, 3, 2)
def part_two(input_file_path: str):
    sum_per_square = defaultdict(int, {0: 1})
    threshold_value = int(open(input_file_path).read())
    for square in spiral_out_keep_going():
        sum_per_square[square] = sum(sum_per_square[square + neighbour] for neighbour in (0, 1, 1 + 1j, 1 - 1j, 1j, -1j, -1, -1 + 1j, -1 - 1j))
        if sum_per_square[square] > threshold_value:
            return sum_per_square[square]


if __name__ == '__main__':
    input_file_path = get_input_file_path(2017, 3)
    part_one(input_file_path)
    part_two(input_file_path)
