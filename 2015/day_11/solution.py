from aoc_base import StrSplitSolution, answer
from more_itertools import windowed


def isLegal(pw):
    def test_for_3():
        for x in windowed(pw, 3):
            ylist = [ord(x[0]) + i for i in range(3)]
            xlist = [ord(y) for y in x]
            if xlist == ylist:
                return True

        return False

    def find_2_doubles():
        idx = 0
        total = 0
        curr = ''

        while idx < len(pw):
            if not curr:
                curr = pw[idx]
                idx += 1
                continue

            if pw[idx] == curr:
                curr = ''
                idx += 1
                total += 1
                if total == 2:
                    return True
                continue

            curr = pw[idx]
            idx += 1

        return False

    if len(pw) != 8:
        return False

    if set(pw) & {'i', 'o', 'l'}:
        return False

    if not find_2_doubles():
        return False

    return test_for_3()


def increment(pw):
    rpw = list(pw[::-1])
    idx = 0

    while idx < len(rpw):
        if rpw[idx] == 'z':
            rpw[idx] = 'a'
            idx += 1
            continue

        if rpw[idx] in 'hnk':
            rpw[idx] = chr(ord(rpw[idx]) + 2)
            break
        rpw[idx] = chr(ord(rpw[idx]) + 1)
        break

    return ''.join(reversed(rpw))


def get_next(pw):
    while True:
        nextpw = increment(pw)
        if isLegal(nextpw):
            return nextpw
        pw = nextpw


class Solution(StrSplitSolution):
    _year = 2015
    _day = 11

    @answer(('vzbxxyzz', 'vzcaabcc'))
    def solve(self) -> int:
        for line in self.input:
            part_1 = get_next(line)
            if self.use_test_data:
                print(f'{line=} {part_1=}')

        return (part_1, get_next(part_1))
