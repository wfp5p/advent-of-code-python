import attrs

from aoc_base import StrSplitSolution, answer


@attrs.define
class WaitInfo:
    mins: int = 0
    bus_id: int = 0


class Solution(StrSplitSolution):
    _year = 2020
    _day = 13

    def __aoc_post_init__(self):
        self.start_time = int(self.input[0])
        self.ids = list(self.input[1].split(','))
        self.int_ids = [int(x) for x in filter(lambda y: y != 'x', self.ids)]

    def part1(self):
        min_wait = WaitInfo()

        for x in self.int_ids:
            div, mod = divmod(self.start_time, x)
            if mod != 0:
                div += 1

            w = x * div - self.start_time
            if min_wait.bus_id == 0 or w < min_wait.mins:
                min_wait.mins = w
                min_wait.bus_id = x

        return min_wait.mins * min_wait.bus_id

    @answer((296, None))
    def solve(self) -> tuple[int, int]:
        part_1 = self.part1()
        return (part_1, None)
