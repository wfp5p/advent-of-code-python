import re

from aoc_base import TextSolution, answer


def sum_stuff(line):
    total = 0
    for m in re.finditer(r'mul\((\d{1,3}),(\d{1,3})\)', line, re.DOTALL):
        total += int(m[1]) * int(m[2])
    return total


class Solution(TextSolution):
    _year = 2024
    _day = 3

    @answer(191183308)
    def part_1(self):
        return sum_stuff(self.input)

    @answer(92082041)
    def part_2(self):
        filtered = re.sub(r'don\'t\(\).*?do\(\)', '#', self.input, flags=re.DOTALL)
        return sum_stuff(filtered)
