from aoc_base import TextSolution, answer


class Solution(TextSolution):
    _year = 2015
    _day = 1

    def part1(self):
        result = 0
        for c in self.input:
            if c == '(':
                result += 1
            if c == ')':
                result -= 1
        return result

    def part2(self):
        floor = 0
        for pos, c in enumerate(self.input, start=1):
            if c == '(':
                floor += 1
            if c == ')':
                floor -= 1

            if floor == -1:
                return pos

        return None

    @answer((138, 1771))
    def solve(self) -> tuple[int, int]:
        part_1 = self.part1()
        part_2 = self.part2()

        return (part_1, part_2)
