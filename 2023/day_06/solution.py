import math

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class Race:
    time: int = attrs.field(converter=int)
    distance: int = attrs.field(converter=int)

    def part1(self):
        for hold in range(self.time):
            d = hold * (self.time - hold)
            if d > self.distance:
                yield hold


class Solution(StrSplitSolution):
    _year = 2023
    _day = 6

    def __aoc_post_init__(self):
        time_list = list(self.input[0].removeprefix('Time:').split())
        dist_list = list(self.input[1].removeprefix('Distance:').split())

        self.race2 = Race(''.join(time_list), ''.join(dist_list))

        self.races = [Race(x[0], x[1]) for x in zip(time_list, dist_list, strict=False)]

    @answer((2344708, 30125202))
    def solve(self) -> tuple[int, int]:
        part1_list = [len(list(race.part1())) for race in self.races]
        part_1 = math.prod(part1_list)

        part_2 = len(list(self.race2.part1()))

        return (part_1, part_2)
