from functools import reduce

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path, yield_lines


def _yield_windows(input_file_path: str):
    line_yielder = yield_lines(input_file_path)
    windows = [int(next(line_yielder)) for _ in range(3)]
    windows[0] += windows[1] + windows[2]
    windows[1] += windows[2]

    for line in line_yielder:
        yield windows.pop(0)
        windows.append(int(line))
        windows[0] += windows[-1]
        windows[1] += windows[-1]

    yield windows.pop(0)


def _count_increases(measurements):
    prev_measurement = 9999999999999
    return sum(prev_measurement < (prev_measurement := measurement) for measurement in measurements)


@register_solution(2021, 1, 1)
def part_one(input_file_path: str):
    return _count_increases(map(int, yield_lines(input_file_path)))


@register_solution(2021, 1, 2)
def part_two(input_file_path: str):
    return _count_increases(_yield_windows(input_file_path))


if __name__ == '__main__':
    input_file_path = get_input_file_path(2021, 1)
    part_one(input_file_path)
    part_two(input_file_path)
