#! /usr/bin/python

import argparse
import re

from pylibwfp import file_arg_exist

RS = re.compile(r'mul\((\d{1,3}),(\d{1,3})\)')


def sumLine(line):
    total = 0
    for x in re.finditer(RS, line):
        if args.verbose:
            print(x)
        total += int(x.group(1)) * int(x.group(2))

    return total


def main():
    """main"""
    argp = argparse.ArgumentParser(description='Advent Skeleton')
    argp.add_argument('-d', '--debug', help='debug', action='store_true')
    argp.add_argument('-v', '--verbose', help='verbose', action='store_true')
    argp.add_argument('infile', help='Input file', type=file_arg_exist())
    global args  # noqa: PLW0603
    args = argp.parse_args()

    total = 0
    with open(args.infile, encoding='utf-8') as f:
        for line in f:
            total += sumLine(line)

    print(f'sum: {total}')


if __name__ == '__main__':
    main()
