from collections import Counter
from functools import reduce
from math import prod
from operator import itemgetter, mul

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path


class CounterLeast(Counter):
    def least_common(self, n=None):
        by_least_common = sorted(self.items(), key=itemgetter(1))
        return by_least_common if n is None else by_least_common[:n]


@register_solution(2026, 1, 1)
def part_one(input_file_path: str):
    return prod(map(itemgetter(0), CounterLeast(int(l.strip()) for l in open(input_file_path).readlines()).most_common(3)))


@register_solution(2026, 1, 2)
def part_two(input_file_path: str):
    return prod(map(itemgetter(0), CounterLeast(int(l.strip()) for l in open(input_file_path).readlines()).least_common(3)))


if __name__ == '__main__':
    input_file_path = get_input_file_path(2026, 1)
    part_one(input_file_path)
    part_two(input_file_path)
