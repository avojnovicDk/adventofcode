from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path


@register_solution(2026, 3, 1)
def part_one(input_file_path: str):
    trees = {
        i + j * 1j
        for i, line in enumerate(open(input_file_path))
        for j, c in enumerate(line)
        if c == '#'
    }
    return sum(
        1
        for tree in trees
        for i in range(1, int(max(max(x.imag, x.real) for x in trees)) - int(max(tree.imag, tree.real)) + 1)
        if trees.issuperset({tree + i * step for step in (1, 1j, 1 + 1j)})
    )


@register_solution(2026, 3, 2)
def part_two(input_file_path: str):
    trees = dict()
    for i, line in enumerate(open(input_file_path)):
        for j, c in enumerate(line):
            if c == '#':
                trees[i + j * 1j] = set()
                for k in trees:
                    if k.imag < j:
                        trees[k].add(i + j * 1j)
    return sum(
        1
        for x, candidates in trees.items()
        for y in candidates
        if x + (y - x) * (-1j) in trees and y + (y - x) * (-1j) in trees
        
    )


if __name__ == '__main__':
    input_file_path = get_input_file_path(2026, 3)
    part_one(input_file_path)
    part_two(input_file_path)
