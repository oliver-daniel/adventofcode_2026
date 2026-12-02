from utils.files import read
from collections import Counter
from operator import mul, itemgetter
from functools import reduce

N = read(1).splitlines()
c = Counter(map(int, N)).most_common()

def p1():
    top_3 = map(itemgetter(0), c[:3])
    return reduce(mul, top_3)

def p2():
    bottom_3 = map(itemgetter(0), c[-3:])
    return reduce(mul, bottom_3)

if __name__ == '__main__':
    print('--- Day 1 Part 1 ---')
    print(r1 := p1())
    print('\n--- Day 1 Part 2 ---')
    print(p2())