from utils.files import read
from collections import Counter
from operator import mul, itemgetter
from functools import reduce

N = read(1).splitlines()
c = Counter(map(int, N))

def p1():
    top_3 = map(itemgetter(0), c.most_common(3))
    return reduce(mul, top_3)

def p2():
    all_ = sorted(c.items(), key=itemgetter(1), reverse=True)
    bottom_3 = map(itemgetter(0), all_[-3:])
    return reduce(mul, bottom_3)

if __name__ == '__main__':
    print(r1 := p1())
    print(p2())