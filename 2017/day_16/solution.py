from aoc_base import StrSplitSolution, answer

import attrs
import string

@attrs.define
class Programs:
    size: int = attrs.field(default=16)
    seq: str = attrs.field(init=False)

    def __attrs_post_init__(self):
        self.seq = list(string.ascii_lowercase[:self.size])

    def __str__(self):
        return ''.join(self.seq)

    def spin(self, x):
        x = int(x)
        self.seq = self.seq[-x:] + self.seq[:-x]

    def xchange(self, xy):
        x = int(xy[0])
        y = int(xy[1])
        self.seq[x], self.seq[y] = self.seq[y], self.seq[x]

    def partner(self, ab):
        self.xchange((self.seq.index(ab[0]), self.seq.index(ab[1])))

    def operation(self, astr):
        match astr[0]:
            case 's':
                self.spin(astr[1:])
            case 'x':
                self.xchange(astr[1:].split('/'))
            case 'p':
                self.partner(astr[1:].split('/'))

class Solution(StrSplitSolution):
    _year = 2017
    _day = 16
    separator = ','


    @answer(('dcmlhejnifpokgba', None))
    def solve(self):
        if self.use_test_data:
            programs = Programs(5)
        else:
            programs = Programs()

        for op in self.input:
            programs.operation(op)

        part_1 = str(programs)

        return (part_1, None)
