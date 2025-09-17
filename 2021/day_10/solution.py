from collections import deque

from aoc_base import StrSplitSolution, answer
from loguru import logger

closing_chars = {'}': '{', ')': '(', ']': '[', '>': '<'}

char_points = {
    ')': 3,
    ']': 57,
    '}': 1197,
    '>': 25137,
    '(': 1,
    '[': 2,
    '{': 3,
    '<': 4,
}


class Brackets:
    def __init__(self):
        self.lastOpen = deque()

    def add_and_check(self, char):
        if char not in closing_chars:
            self.lastOpen.append(char)
            return True

        # char is a closing bracket
        mc = closing_chars[char]
        return mc == self.lastOpen.pop()

    def bad_line(self, line):
        """return False if no bad chars, else return first bad char"""
        for c in line:
            if not self.add_and_check(c):
                return c
        return False

    def score_line(self):
        score = 0
        for char in reversed(self.lastOpen):
            score *= 5
            score += char_points[char]
        return score


class Solution(StrSplitSolution):
    _year = 2021
    _day = 10

    @answer((266301, 3404870164))
    def solve(self) -> tuple[int, int]:
        part_1 = 0
        scores = []

        for line in self.input:
            brackets = Brackets()
            if bad_char := brackets.bad_line(line):
                logger.debug(f'{line=} {bad_char=}')
                part_1 += char_points[bad_char]
            else:
                score = brackets.score_line()
                logger.debug(f'{line=} {score=}')
                scores.append(score)

        part_2 = sorted(scores)[len(scores) // 2]

        return (part_1, part_2)
