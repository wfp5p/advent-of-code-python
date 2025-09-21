from aoc_base import IntSplitSolution, answer


def processNode(data):
    """the recursive way
    nodeSum is the sum of the metadata (used for part 1)
    *Score is score of the node (used for part 2)

    yes my var names suck
    """

    numChild = data[0]
    numMeta = data[1]
    data = data[2:]

    part_1 = 0
    childScores = []

    for _ in range(numChild):
        childSum, childScore, data = processNode(data)
        part_1 += childSum
        childScores.append(childScore)

    # read meta and advance data pointer
    currentMeta = data[:numMeta]
    data = data[numMeta:]

    currentSum = sum(currentMeta)
    part2Score = currentSum  # this will only be correct if this node has no children
    part_1 += currentSum

    if numChild != 0:
        part2Score = 0
        for i in currentMeta:
            if 1 <= i <= len(childScores):
                part2Score += childScores[i - 1]

    return part_1, part2Score, data


class Solution(IntSplitSolution):
    separator = ' '
    _year = 2018
    _day = 8

    @answer((45865, 22608))
    def solve(self) -> tuple[int, int]:
        part_1, part_2, _ = processNode(self.input)

        return (part_1, part_2)
