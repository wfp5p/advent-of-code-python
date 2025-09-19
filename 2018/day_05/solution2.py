import string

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
    """non recursive version of complete_react"""
    before = startPoly
    while True:
        after = react_once(before)
        if after == before:
            return after
        before = after


def strip_and_react(poly):
    """part_1 score is our starting lowest score"""
    lowScore = len(poly)
    for letter in string.ascii_lowercase:
        stripSet = (letter, letter.upper())
        lowScore = min(
            lowScore,
            len(complete_react(''.join([c for c in poly if c not in stripSet]))),
        )

    return lowScore


class Solution(TextSolution):
    _year = 2018
    _day = 5

    @answer((10762, 6946))
    def solve(self) -> tuple[int, int]:
        part_1_str = complete_react(self.input)
        part_1 = len(part_1_str)
        part_2 = strip_and_react(part_1_str)

        return (part_1, part_2)
