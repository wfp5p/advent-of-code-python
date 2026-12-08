import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class PW1:
    pw: str
    pw_start: int = attrs.field(converter=int)
    pw_length: int = attrs.field(converter=int)
    current_step: int = attrs.field(init=False, default=0)

    @classmethod
    def fromInput(cls, alist):
        x = [x.split(': ')[1] for x in alist]
        return cls(*x)

    def step(self):
        if self.current_step == 0:
            self.pw += self.pw[0]
            self.current_step = 1
            return

        self.pw += self.pw[self.current_step * 2 : self.current_step - 1 : -1]
        self.current_step += 1

    def getPassword(self):
        self.pw_start + self.pw_length
        if len(self.pw) < self.pw_start + self.pw_length:
            return None

        return self.pw[self.pw_start - 1 : self.pw_start + self.pw_length - 1]


class Solution(StrSplitSolution):
    _year = 2026
    _day = 8

    @answer('ngtrwmtgjwmkktrw')
    def part_1(self):
        pw = PW1.fromInput(self.input)

        while pw.getPassword() is None:
            pw.step()

        return pw.getPassword()

    @answer(None)
    def part_2(self):
        pass
