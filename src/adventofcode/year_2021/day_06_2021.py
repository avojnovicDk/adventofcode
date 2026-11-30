from typing import Counter

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path, read_file


@register_solution(2021, 6, 1)
def part_one(input_file_path: str):
    state = [int(i) for i in open(input_file_path).read().strip().split(',')]

    for _ in range(80):
        state += [9] * Counter(state)[0]
        state = [i - 1 if i > 0 else 6 for i in state]
    return len(state)


@register_solution(2021, 6, 2)
def part_two(input_file_path: str):
    state = [Counter([int(i) for i in open(input_file_path).read().strip().split(',')])[i] for i in range(9)]
    
    for _ in range(256):
        state.append(state.pop(0))
        state[6] += state[-1]

    return (sum(state))


if __name__ == '__main__':
    input_file_path = get_input_file_path(2021, 6)
    part_one(input_file_path)
    part_two(input_file_path)
