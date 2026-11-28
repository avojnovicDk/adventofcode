from dataclasses import dataclass
from typing import Callable, Iterable

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path
from adventofcode.util.input_helpers import get_input_file_path, yield_lines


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


def _is_real_reflection(lr_parts: Iterable[tuple[str, str]]):
    return all(left == right for left, right in lr_parts)


def _is_almost_reflection(lr_parts: Iterable[tuple[str, str]]):
    smudge_count = 0
    for left, right in lr_parts:
        smudge_count += sum(map(lambda x: x[0] != x[1], zip(left, right)))
        if smudge_count > 1:
            return False
    return smudge_count == 1


def _yield_lr_parts(pattern: list[str], reflection_line: int):
    for line in pattern:
        yield (
            line[max(0, reflection_line * 2 - len(line)): reflection_line],
            line[reflection_line * 2 - 1: reflection_line - 1: -1]
        )


def _find_reflection(pattern: list[str], is_reflection: Callable):
    for reflection_line in range(1, len(pattern[0])):
        if is_reflection(_yield_lr_parts(pattern, reflection_line)):
            return reflection_line


def _summarize_notes(input_file_path: str, is_reflection: Callable):
    return sum(
        _find_reflection(pattern, is_reflection) or
        _find_reflection(_transpose(pattern), is_reflection) * 100
        for pattern in _yield_patterns(input_file_path)
    )


def _transpose(pattern: list[str]) -> list[str]:
    return list(map(lambda x: ''.join(x), zip(*pattern)))


@register_solution(2023, 13, 1)
def part_one(input_file_path: str):
    return _summarize_notes(input_file_path, _is_real_reflection)
        
    
@register_solution(2023, 13, 2)
def part_two(input_file_path: str):
    return _summarize_notes(input_file_path, _is_almost_reflection)


if __name__ == '__main__':
    input_file_path = get_input_file_path(2023, 13)
    part_one(input_file_path)
    part_two(input_file_path)

