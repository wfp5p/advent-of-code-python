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

    @answer((71502, 0))
    def solve(self) -> tuple[int, int]:
        allElves = [ElfCals(elf) for elf in chunkIt(self.input)]

        part_1 = max(x.totalCals for x in allElves)
        print(part_1)

        return (part_1, 0)
