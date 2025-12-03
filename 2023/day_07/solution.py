from collections import Counter
from enum import IntEnum
from functools import cached_property

import attrs

from aoc_base import StrSplitSolution, answer


class Rank(IntEnum):
    HC = 1
    ONEP = 2
    TWOP = 3
    THREE = 4
    FULL = 5
    FOUR = 6
    FIVE = 7


@attrs.define
class Hand:
    cards: str = attrs.field(eq=True)
    value: int = attrs.field(default=0, eq=False, converter=int)
    ORDER = '23456789TJQKA'

    @cached_property
    def sort_key(self):
        return tuple(self.ORDER.index(c) for c in self.cards)

    @cached_property
    def rank(self):  # noqa: PLR0911
        ccount = Counter(self.cards).most_common()

        match len(ccount), ccount[0][1]:
            case 1, _:
                return Rank.FIVE
            case 2, 4:
                return Rank.FOUR
            case 2, 3:
                return Rank.FULL
            case 3, 3:
                return Rank.THREE
            case 3, 2:
                return Rank.TWOP
            case 4, 2:
                return Rank.ONEP
            case 5, 1:
                return Rank.HC
            case _:
                raise ValueError

    def __lt__(self, other):
        if self.rank == other.rank:
            return self.sort_key < other.sort_key
        return self.rank < other.rank


class Solution(StrSplitSolution):
    _year = 2023
    _day = 7

    def __aoc_post_init__(self):
        hands = []
        for row in self.input:
            x = row.split()
            hands.append(Hand(x[0], x[1]))
        self.hands = hands

    @answer(251545216)
    def part_1(self):
        total = 0
        for rank, hand in enumerate(sorted(self.hands), start=1):
            total += rank * hand.value

        return total

    def part_2(self):
        pass
