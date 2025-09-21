from aoc_base import IntSplitSolution, answer


def processNode(data):
    """the recursive way"""
    numChild = data[0]
    numMeta = data[1]
    data = data[2:]

    metaSum = 0

    for _ in range(numChild):
        nodeSum, data = processNode(data)
        metaSum += nodeSum

    metaSum += sum(data[:numMeta])

    data = data[numMeta:]

    return metaSum, data


class Solution(IntSplitSolution):
    separator = ' '
    _year = 2018
    _day = 8

    @answer((45865, None))
    def solve(self) -> tuple[int, int]:
        part_1, _ = processNode(self.input)

        return (part_1, None)
