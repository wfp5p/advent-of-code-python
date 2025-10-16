from aoc_base import StrSplitSolution, answer


def gen_str(stopper):
    val = '37'
    e1 = 0
    e2 = 1

    while val[-(len(stopper) + 1) : -1] != stopper:
        s1 = int(val[e1])
        s2 = int(val[e2])
        val += str(s1 + s2)
        e1 = (e1 + s1 + 1) % len(val)
        e2 = (e2 + s2 + 1) % len(val)

    return val


class Solution(StrSplitSolution):
    _year = 2018
    _day = 14

    @answer(('1191216109', 20268576))
    def solve(self) -> tuple[int, int]:
        astr = gen_str(self.input[0])

        x = int(self.input[0])
        part_1 = astr[x : x + 10]
        part_2 = astr.index(self.input[0])

        return (part_1, part_2)
