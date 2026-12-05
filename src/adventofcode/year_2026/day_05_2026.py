from functools import reduce
from itertools import product
from math import floor

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path


def _press(button, display):
    if button.isdigit():
        return display * 10 + int(button)
    elif button[0] == '*':
        return display * int(button[1:])
    elif button[0] == '/':
        return floor(display / int(button[1:]))
    elif "->" in button:
        return int(str(display).replace(*button.split('->')))
    elif button == "oct":
        return int(oct(display)[2:])
    elif button == "bksp":
        return display // 10


@register_solution(2026, 5, 1)
def part_one(input_file_path: str):
    return sum(
        set(
            reduce(lambda display, button: _press(button, display), buttons, 0)
            for buttons in product((b[1: -1] for b in open(input_file_path).readline().split()), repeat=3)
        )
    )


def _calc_all_displays(buttons):
    all_displays, unchecked_displays = set(), {0}
    while unchecked_displays:
        display = unchecked_displays.pop()
        for button in buttons:
            new_display = _press(button, display)
            if new_display not in all_displays and len(str(new_display)) <= 4:
                unchecked_displays.add(new_display)
                all_displays.add(new_display)
    return all_displays


@register_solution(2026, 5, 2)
def part_two(input_file_path: str):
    return sum(_calc_all_displays(set(b[1: -1] for b in open(input_file_path).readline().split())))


if __name__ == '__main__':
    input_file_path = get_input_file_path(2026, 5)
    part_one(input_file_path)
    part_two(input_file_path)
