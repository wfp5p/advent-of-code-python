import attrs

from aoc_base import IntSolution, answer


@attrs.define
class Clist:
    step_size: int
    idx: int = 0
    data: list[int] = attrs.field(init=False, factory=list)

    def __attrs_post_init__(self):
        self.data = [0]

    def step_forward(self):
        """move idx forward by step_size"""
        self.idx = (self.idx + self.step_size) % len(self.data)

    @property
    def curVal(self):
        return self.data[self.idx]

    @property
    def nextVal(self):
        idx = (self.idx + 1) % len(self.data)
        return self.data[idx]

    def insert(self, x):
        self.step_forward()
        self.idx += 1
        self.data.insert(self.idx, x)


class Solution(IntSolution):
    _year = 2017
    _day = 17

    @answer((596, None))
    def solve(self) -> tuple[int, int]:
        clist = Clist(self.input)

        for x in range(1, 2018):
            clist.insert(x)

        part_1 = clist.nextVal

        return (part_1, None)
