import itertools

from aoc_base import TextSolution, answer
from loguru import logger


class Solution(TextSolution):
    _year = 2017
    _day = 1

    @answer((1182, 1152))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        part_2 = 0

        data = self.input + self.input[0]
        for c in itertools.pairwise(data):
            if c[0] == c[1]:
                part_1 += int(c[0])

        circleData = self.input + self.input
        dataLen = len(self.input)
        stepSize = dataLen // 2
        logger.trace(f'{circleData=} {dataLen=} {stepSize=}')
        for x in range(dataLen):
            a = circleData[x]
            b = circleData[stepSize + x]
            logger.trace(f'{a=} {b=}')
            if a == b:
                part_2 += int(circleData[x])

        return (part_1, part_2)
