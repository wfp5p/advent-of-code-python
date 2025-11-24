import re
from itertools import cycle

import attrs

from aoc_base import StrSplitSolution, answer


@attrs.define
class D_Die:
    max_value: int = 100
    rolls: int = 0

    def roll(self):
        current = self.rolls
        self.rolls += 1
        div, mod = divmod(current, self.max_value)
        if div == 0:
            return current + 1
        return mod + 1


@attrs.define
class Player:
    position: int
    score: int = 0

    def move(self, x):
        """move x spaces"""
        newP = self.position + x
        mod = newP % 10
        if mod == 0:
            self.position = 10
        else:
            self.position = mod

        self.score += self.position


class Solution(StrSplitSolution):
    _year = 2021
    _day = 21

    def __aoc_post_init__(self):
        start_pos = [None, None]
        for line in self.input:
            if m := re.search(r'^Player (\d) .*:\s+(\d+)', line):
                start_pos[int(m[1]) - 1] = int(m[2])

        self.start_pos = start_pos

    @answer((853776, None))
    def solve(self) -> tuple[int, int]:
        players = [Player(x) for x in self.start_pos]
        die = D_Die()
        cycle_01 = cycle([0, 1])

        while True:
            curr = players[next(cycle_01)]
            roll3 = sum(die.roll() for _ in range(3))
            curr.move(roll3)
            if curr.score >= 1000:
                break

        other_player = players[next(cycle_01)]
        part_1 = other_player.score * die.rolls

        return (part_1, None)
