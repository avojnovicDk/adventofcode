from dataclasses import dataclass

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path
from adventofcode.util.input_helpers import get_input_file_path, yield_lines


###################################
# it is a beauty I cannot let go! #
###################################
# def _find_reflection(pattern: list[str]):
#     for line_index in range(1, len(pattern[0])):
#         if all(line[max(0, line_index * 2 - len(line)): line_index] == line[line_index * 2 - 1: line_index - 1: -1] for line in pattern):
#             return line_index


def _yield_patterns(input_file_path: str):
    pattern = []
    for line in yield_lines(input_file_path):
        line = line.strip()
        if line:
            pattern.append(line)
        else:
            if pattern:
                yield pattern
            pattern = []
    if pattern:
        yield pattern


def _is_reflection(pattern: list[str], reflection_line: int, smudge_target: int):
    for line in pattern:
        left = line[max(0, reflection_line * 2 - len(line)): reflection_line]
        right = line[reflection_line * 2 - 1: reflection_line - 1: -1]
        smudge_target -= sum(map(lambda x: x[0] != x[1], zip(left, right)))
        if smudge_target < 0:
            return False
    return smudge_target == 0


def _find_reflection(pattern: list[str], smudge_target: int):
    for reflection_line in range(1, len(pattern[0])):
        if _is_reflection(pattern, reflection_line, smudge_target):
            return reflection_line


def _summarize_notes(input_file_path: str, smudge_target: int = 0):
    return sum(
        _find_reflection(pattern, smudge_target) or
        _find_reflection(_transpose(pattern), smudge_target) * 100
        for pattern in _yield_patterns(input_file_path)
    )

def _transpose(pattern: list[str]) -> list[str]:
    return list(map(lambda x: ''.join(x), zip(*pattern)))


@register_solution(2023, 13, 1)
def part_one(input_file_path: str):
    return _summarize_notes(input_file_path)
        
    
@register_solution(2023, 13, 2)
def part_two(input_file_path: str):
    return _summarize_notes(input_file_path, 1)


if __name__ == '__main__':
    input_file_path = get_input_file_path(2023, 13)
    part_one(input_file_path)
    part_two(input_file_path)

