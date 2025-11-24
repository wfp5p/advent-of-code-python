import functools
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


def move_player(player, x):
    """move frozen player x spaces, return a new frozen player"""
    newP = player.position + x
    mod = newP % 10
    if mod == 0:
        newP = 10
    else:
        newP = mod

    score = player.score + newP

    return Frozen_Player(newP, score)


@attrs.define(frozen=True)
class Frozen_Player:
    """Makes hashable so that functools.cache will work for part 2"""

    position: int
    score: int = 0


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


MULTS = {6: 7, 5: 6, 7: 6, 4: 3, 8: 3, 3: 1, 9: 1}


@functools.cache
def p2_round(p1, p2):
    if p1.score >= 21:
        return 1, 0
    if p2.score >= 21:
        return 0, 1

    score = (0, 0)

    for x in range(3, 10):
        new_p1 = move_player(p1, x)
        p2_win, p1_win = p2_round(p2, new_p1)

        p1_win *= MULTS[x]
        p2_win *= MULTS[x]

        score = (score[0] + p1_win, score[1] + p2_win)

    return score


class Solution(StrSplitSolution):
    _year = 2021
    _day = 21

    def __aoc_post_init__(self):
        start_pos = [None, None]
        for line in self.input:
            if m := re.search(r'^Player (\d) .*:\s+(\d+)', line):
                start_pos[int(m[1]) - 1] = int(m[2])

        self.start_pos = start_pos

    @answer((853776, 301304993766094))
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

        # part 2
        players = [Frozen_Player(x) for x in self.start_pos]

        part_2 = max(p2_round(players[0], players[1]))

        return (part_1, part_2)
