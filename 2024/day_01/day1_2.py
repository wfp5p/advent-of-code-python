#! /usr/bin/python

from collections import Counter


def main():
    """main"""
    a = []
    b = Counter()
    with open('input.txt', encoding='utf-8') as f:
        for line in f:
            nums = line.split()
            a.append(int(nums[0]))
            b[int(nums[1])] += 1

    d = 0
    for i in a:
        d += i * b[i]

    print(d)


if __name__ == '__main__':
    main()
