import re
from itertools import product

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class Card:
    number: str
    wins: set[int]
    held: set[int]

    @classmethod
    def from_row(cls, row):
        m = re.search(r'^Card\s+(\d+):\s+(.*)$', row)
        if not m:
            raise ValueError

        card = m[1]
        numbers = m[2].split('|')

        return cls(card, set(numbers[0].split()), set(numbers[1].split()))

    def winners(self):
        return self.wins & self.held


class Solution(StrSplitSolution):
    _year = 2023
    _day = 4

    def __aoc_post_init__(self):
        self.cards = [Card.from_row(row) for row in self.input]

    @answer((17782, 8477787))
    def solve(self):
        part_1 = 0

        wins = [len(card.winners()) for card in self.cards]

        part_1 = sum(2 ** (x - 1) if x else 0 for x in wins)

        # part 2
        total_cards = [1] * len(self.cards)

        idx = 0
        while idx < len(total_cards):
            for _, x in product(range(total_cards[idx]), range(wins[idx])):
                total_cards[idx + x + 1] += 1

            idx += 1

        part_2 = sum(total_cards)

        return (part_1, part_2)
