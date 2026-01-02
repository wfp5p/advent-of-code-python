import itertools
import re
from collections import deque

from aoc_base import StrSplitSolution, answer
from more_itertools import flatten


def stupidCalc(svalue):
    arr = svalue.split()
    total = int(arr[0])

    for i in itertools.batched(arr[1:], 2):
        match i[0]:
            case '|':
                total = int(f'{total}{i[1]}')
            case '+':
                total += int(i[1])
            case '*':
                total *= int(i[1])

    return total


class Combos:
    def __init__(self, operators='+*'):
        self._combos = []
        self._operators = operators

    def makeCombos(self, iterable):
        def comboPair(a, b):
            for o in self._operators:
                yield f'{a} {o} {b}'

        D = deque(iterable)
        self._combos = list(comboPair(D.popleft(), D.popleft()))

        while len(D) > 0:
            c = D.popleft()
            self._combos = list(flatten([comboPair(i, c) for i in self._combos]))

    def cleanCombos(self, op='|'):
        def cleaner(alist):
            for line in alist:
                if line.count(op) <= 1:
                    yield line

        self._combos = list(cleaner(self._combos))

    def getCombos(self):
        return self._combos


def makeData(input_data):
    retval = []
    for row in input_data:
        m = re.search(r'^(\d+):\s+(.*)', row)
        retval.append({'target': int(m[1]), 'values': [int(x) for x in m[2].split()]})
    return retval


class Solution(StrSplitSolution):
    _year = 2024
    _day = 7

    @answer((1545311493300, 169122112716571))
    def solve(self) -> tuple[int, int]:
        totals = [0, 0]
        for i in makeData(self.input):
            combos = Combos()
            combos.makeCombos(i['values'])
            if any(stupidCalc(x) == i['target'] for x in combos.getCombos()):
                totals[0] += i['target']
                totals[1] += i['target']
                continue

            combos = Combos('+*|')
            combos.makeCombos(i['values'])
            if any(stupidCalc(x) == i['target'] for x in combos.getCombos()):
                totals[1] += i['target']

        return tuple(totals)
