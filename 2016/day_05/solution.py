import hashlib

from aoc_base import StrSplitSolution, answer


def getdigest(txt):
    return hashlib.md5(txt.encode()).hexdigest()


def getpw1(txt):
    retval = ''
    val = 1

    while len(retval) < 8:
        astr = txt + str(val)
        amd5 = getdigest(astr)
        if amd5[:5] == '00000':
            retval += amd5[5]
        val += 1
    return retval


class Solution(StrSplitSolution):
    _year = 2016
    _day = 5

    @answer(('f97c354d', None))
    def solve(self) -> tuple[int, int]:
        part_1 = getpw1(self.input[0])

        return (part_1, None)
