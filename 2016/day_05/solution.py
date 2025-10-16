import hashlib
import string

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


def getpw2(txt):
    retval = [None for _ in range(8)]
    val = 1

    while not all(retval):
        astr = txt + str(val)
        amd5 = getdigest(astr)
        if amd5[:5] == '00000' and amd5[5] in string.octdigits:
            pos = int(amd5[5])
            if retval[pos] is None:
                retval[pos] = amd5[6]
        val += 1
    return ''.join(retval)


class Solution(StrSplitSolution):
    _year = 2016
    _day = 5

    @answer(('f97c354d', '863dde27'))
    def solve(self) -> tuple[int, int]:
        part_1 = getpw1(self.input[0])
        part_2 = getpw2(self.input[0])

        return (part_1, part_2)
