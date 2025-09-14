import attrs

from aoc_base import StrSplitSolution, answer


@attrs.define
class Position:
    Hpos: int = 0
    Vpos: int = 0

    def update(self, movement):
        match movement:
            case ('forward', x):
                self.Hpos += x
            case ('down', x):
                self.Vpos += x
            case ('up', x):
                self.Vpos -= x
            case _:
                print(f'{movement=}')


class Solution(StrSplitSolution):
    _year = 2021
    _day = 2

    def splitter(self):
        for item in self.input:
            x = item.split()
            yield (x[0], int(x[1]))

    @answer(2117664)
    def part_1(self) -> int:
        currPos = Position()

        for item in self.splitter():
            currPos.update(item)

        print(f'{currPos.Hpos=}')

        return currPos.Hpos * currPos.Vpos

    # @answer(1234)
    def part_2(self) -> int:
        pass

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
