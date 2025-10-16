import hashlib

from aoc_base import StrSplitSolution, answer


def getdigest(txt):
    return hashlib.md5(txt.encode()).hexdigest()


def getVal(txt):
    val = 1
    while True:
        astr = txt + str(val)
        amd5 = getdigest(astr)
        if amd5[:5] == '00000':
            return val
        val += 1


class Solution(StrSplitSolution):
    _year = 2015
    _day = 4

    @answer((282749, None))
    def solve(self) -> tuple[int, int]:
        part_1 = getVal(self.input[0])

        return (part_1, None)
