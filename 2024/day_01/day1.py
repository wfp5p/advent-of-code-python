#! /usr/bin/python


def main():
    """main"""
    a = []
    b = []
    with open('input.txt', encoding='utf-8') as f:
        for line in f:
            nums = line.split()
            a.append(int(nums[0]))
            b.append(int(nums[1]))

    d = 0
    for row in zip(sorted(a), sorted(b)):
        d += abs(row[1] - row[0])

    print(d)


if __name__ == '__main__':
    main()
