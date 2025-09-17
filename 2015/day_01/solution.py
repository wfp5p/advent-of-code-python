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


    @answer((138, None))
    def solve(self) -> tuple[int, int]:
        part_1 = self.part1()
        part_2 = None

        return (part_1, part_2)
