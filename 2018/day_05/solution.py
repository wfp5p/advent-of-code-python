from loguru import logger

from aoc_base import TextSolution, answer


class Reactor:
    def __init__(self):
        self.val = 0

    def add(self, char):
        charVal = ord(char)
        if not self.val:
            self.val = charVal
            return ''

        if abs(charVal - self.val) == 32:  # it reacted
            self.val = 0
            return ''

        retVal = chr(self.val)
        self.val = charVal
        return retVal

    def get_char(self):
        if self.val:
            return chr(self.val)
        return ''


def react_once(astring):
    retStr = ''
    r = Reactor()

    for char in astring:
        add_char = r.add(char)
        retStr += add_char

    retStr += r.get_char()
    return retStr


def complete_react(startPoly):
    if (newPoly := react_once(startPoly)) == startPoly:
        return startPoly
    return complete_react(newPoly)


class Solution(TextSolution):
    _year = 2018
    _day = 5

    @answer((10762, None))
    def solve(self) -> tuple[int, int]:
        part1_str = complete_react(self.input)
        part_1 = len(part1_str)

        logger.debug(f'{self.input=} {part1_str=}')

        return (part_1, None)
