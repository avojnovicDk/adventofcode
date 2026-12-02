from collections import Counter
from itertools import cycle, takewhile

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path


@register_solution(2026, 2, 1)
def part_one(input_file_path: str):
    waypoints = cycle('oygbvr')
    return sum(
        len(list(takewhile(lambda w: w != command, waypoints))) + 1
        for command in open(input_file_path).readline().strip()
    )


@register_solution(2026, 2, 2)
def part_two(input_file_path: str):
    program = Counter(open(input_file_path).readline().strip())
    total = 0
    distance = 7
    for c in 'rvbgyo':
        distance -= 1
        if program[c]:
            total += distance + 6 * (program[c] - 1)
            distance = 6
    return total


if __name__ == '__main__':
    input_file_path = get_input_file_path(2026, 2)
    part_one(input_file_path)
    part_two(input_file_path)
