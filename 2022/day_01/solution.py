from aoc_base import StrSplitSolution, answer


class ElfCals:
    def __init__(self, elf):
        self.meals = [int(x) for x in elf]

    @property
    def totalCals(self):
        return sum(self.meals)


def chunkIt(data):
    if data[-1]:
        data.append('')

    alist = []
    for item in data:
        if not item:
            yield alist
            alist = []
        else:
            alist.append(item)


class Solution(StrSplitSolution):
    _year = 2022
    _day = 1

    # @answer(1234)
    # def part_1(self) -> int:
    #     pass

    # @answer(1234)
    # def part_2(self) -> int:
    #     pass

    @answer((71502, 208191))
    def solve(self) -> tuple[int, int]:
        allElves = [ElfCals(elf) for elf in chunkIt(self.input)]

        sorted_cals = sorted([x.totalCals for x in allElves], reverse=True)
        part_1 = sorted_cals[0]

        part_2 = 0
        for item in sorted_cals[:3]:
            part_2 += item

        return (part_1, part_2)
