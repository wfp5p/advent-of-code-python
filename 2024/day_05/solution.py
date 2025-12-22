from functools import cmp_to_key

import attrs
from aoc_base import StrSplitSolution, answer


@attrs.define(frozen=True)
class OrderItem:
    X: int = attrs.field(converter=int)
    Y: int = attrs.field(converter=int)


def testOrder(orderlist, x, y):
    return all(not (x == p.Y and y == p.X) for p in orderlist)


@attrs.define
class OrderList:
    items: tuple[OrderItem] = attrs.field(converter=tuple)

    def bookOk(self, book):
        for page_index in range(len(book) - 1):
            for idx in range(page_index + 1, len(book)):
                if not testOrder(self.items, book[page_index], book[idx]):
                    return False
        return True

    def orderBook(self, oldbook):
        def sortKey(a, b):
            return 0 if testOrder(self.items, a, b) else -1

        new_list = sorted(oldbook.pagelist, key=cmp_to_key(sortKey))
        return Book(new_list, False)  # noqa: FBT003


@attrs.define
class Book:
    pagelist: tuple[int]
    good: bool

    @property
    def middle_page(self):
        mid = len(self.pagelist) // 2
        return self.pagelist[mid]


class Solution(StrSplitSolution):
    _year = 2024
    _day = 5

    separator = '\n\n'

    def __aoc_post_init__(self):
        ol = []
        for line in self.input[0].split('\n'):
            x = line.split('|')
            ol.append(OrderItem(x[0], x[1]))
        self.orderlist = OrderList(ol)

        bl = []
        for line in self.input[1].split('\n'):
            pages = tuple(int(x) for x in line.split(','))
            bl.append(Book(pages, self.orderlist.bookOk(pages)))

        self.booklist = tuple(bl)

    @answer((6267, 5184))
    def solve(self):

        part1 = 0
        part2 = 0

        for book in self.booklist:
            if book.good:
                part1 += book.middle_page
            else:
                newbook = self.orderlist.orderBook(book)
                part2 += newbook.middle_page

        return (part1, part2)
