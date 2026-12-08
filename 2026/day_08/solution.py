import math

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define
class PW1:
    seed: str = attrs.field(on_setattr=attrs.setters.frozen)
    pw_start: int = attrs.field(converter=int)
    pw_length: int = attrs.field(converter=int)
    pw: str = attrs.field(init=False, default='')
    current_step: int = attrs.field(init=False, default=0)

    def __attrs_post_init__(self):
        self.pw = self.seed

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

    def getPassword_better(self):
        def calc_triangle_number(n):
            return (1 + math.isqrt(1 + 8 * n)) // 2

        def get_char(idx):
            if idx < len(self.seed):
                return self.seed[idx]

            m = idx - len(self.seed)
            nthTri = calc_triangle_number(m)
            j = m - nthTri * (nthTri - 1) // 2
            idx = 2 * nthTri - 2 - j
            return get_char(idx)

        start_pos = self.pw_start - 1
        end_pos = start_pos + self.pw_length

        pw = [get_char(idx) for idx in range(start_pos, end_pos)]

        return ''.join(pw)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 8

    @answer(('ngtrwmtgjwmkktrw', 'ggmkngjwrtkngjmw'))
    def solve(self):
        pw = PW1.fromInput(self.input)

        while pw.getPassword() is None:
            pw.step()

        part1 = pw.getPassword()

        # part 2
        assert pw.getPassword_better() == part1

        pw.pw_start += 100000000000000

        return (part1, pw.getPassword_better())
