from collections import Counter

from adventofcode.registry.decorators import register_solution
from adventofcode.util.input_helpers import get_input_file_path, yield_lines


def _clean_hand(hand, with_joker=False):
    hand = hand.replace('T', 'a').replace('J', 'b').replace('Q', 'c').replace('K', 'd').replace('A', 'e')
    if with_joker:
        hand = hand.replace('b', '.')
    return hand


def _get_hand_value(hand):
    order = Counter(hand)
    joker_count = order.pop('.', 0)
    order = [o[1] for o in order.most_common()] or [0]
    order[0] = min(order[0] + joker_count, 5)
    order.append(hand)
    return order


def _get_total_winnings(input_file_path, with_joker=False):
    hand_to_bid = dict(
        _clean_hand(line, with_joker).split()
        for line in yield_lines(input_file_path)
        if line.strip()
    )
    return sum(
        (rank + 1) * int(hand_to_bid[hand])
        for rank, hand in
        enumerate(sorted(hand_to_bid, key=_get_hand_value))
    )

    
@register_solution(2023, 7, 1)
def part_one(input_file_path: str):
    return _get_total_winnings(input_file_path)


@register_solution(2023, 7, 2)
def part_two(input_file_path: str):
    return _get_total_winnings(input_file_path, True)


if __name__ == '__main__':
    input_file_path = get_input_file_path(2023, 7)
    part_one(input_file_path)
    part_two(input_file_path)
