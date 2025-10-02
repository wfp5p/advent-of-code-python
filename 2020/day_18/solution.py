import re

from aoc_base import StrSplitSolution, answer


def calc1(astr):
    alist = astr.strip('()').split()
    retval = int(alist[0])
    op = ''

    for x in alist[1:]:
        if x in '+*':
            op = x
            continue

        match op:
            case '+':
                retval += int(x)
            case '*':
                retval *= int(x)
        op = ''

    return retval


def calc2(astr):
    def indexOf(alist):
        try:
            return alist.index('+')
        except ValueError:
            return None

    alist = astr.strip('()').split()
    while (idx := indexOf(alist)) is not None:
        alist[idx - 1] = str(int(alist[idx - 1]) + int(alist[idx + 1]))
        del alist[idx : idx + 2]

    return calc1(' '.join(alist))


def calc(astr, calcFunc):
    def somting(m):
        return str(calcFunc(m.group(1)))

    paren = re.compile(r'(\([^\(\)]*\))')

    while '(' in astr:
        astr = re.sub(paren, somting, astr)

    return int(calcFunc(astr))


class Solution(StrSplitSolution):
    _year = 2020
    _day = 18

    @answer(3885386961962)
    def part_1(self) -> int:
        answer = 0

        for line in self.input:
            answer += calc(line, calc1)

        return answer

    @answer(112899558798666)
    def part_2(self) -> int:
        answer = 0

        for line in self.input:
            answer += calc(line, calc2)

        return answer
