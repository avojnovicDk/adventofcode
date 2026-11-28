import re

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path, yield_lines


def _part_one(line: str):
    result, balance = 0, 0
    subexp, number = '', ''
    op = '+'
    do_op = lambda n: (result + int(n)) if op == '+' else (result * int(n))

    for c in line:
        if balance > 0:
            if c == ')' and (balance := balance - 1) == 0:
                number = str(_part_one(subexp))
                subexp = ''
            else:
                subexp += c
        else:
            match c:
                case '+' | '*':
                    result = do_op(number)
                    number = ''
                    op = c
                case _:
                    number += c

        if c == '(':
            balance += 1

    return do_op(number)


class A(int):
    def __add__(self, other):
        return A(int(self) * other)
    def __mul__(self, other):
        return A(int(self) + other)


@register_solution(2020, 18, 1)
def part_one(input_file_path: str):
    return sum(_part_one(line) for line in yield_lines(input_file_path))


@register_solution(2020, 18, 2)
def part_two(input_file_path: str):
    return sum(
        eval(re.sub("([0-9]+)", r"A(\1)", line).replace('+', '?').replace('*', '+').replace('?', '*'))
        for line in yield_lines(input_file_path)
    )

if __name__ == '__main__':
    input_file_path = get_input_file_path(2020, 18)
    part_one(input_file_path)
    part_two(input_file_path)
