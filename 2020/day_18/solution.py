import re

from aoc_base import StrSplitSolution, answer


def calcThing(astr):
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


def p1calc(astr):
    def somting(m):
        return str(calcThing(m.group(1)))

    paren = re.compile(r'(\([^\(\)]*\))')

    while '(' in astr:
        astr = re.sub(paren, somting, astr)

    return int(calcThing(astr))


class Solution(StrSplitSolution):
    _year = 2020
    _day = 18

    @answer(3885386961962)
    def part_1(self) -> int:
        answer = 0

        for line in self.input:
            answer += p1calc(line)

        return answer

    @answer(1234)
    def part_2(self) -> int:
        pass
