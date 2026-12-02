from utils import debug, files
from functools import lru_cache

N = files.read(2).splitlines()


@lru_cache
def distance(a, b, string="roygbv"):
    ai, bi = map(string.index, [a, b])

    return bi - ai if bi > ai else bi + (len(string) - ai)


def simulate_naive(ln):
    start = "r"
    t = 0
    for c in ln:
        t += distance(start, c)
        start = c

    return t


def p1():
    ret = []

    for ln in N:
        t = simulate_naive(ln)
        ret.append(t)
        debug(ln, t)

    return ret[-1]


def p2():
    """Too lazy to figure out the optimum here.
    Next thought: start memoizing larger hops.
    ... And after that: it is probably always optimal to put
    all variants of a letter together so that you get all 6 hops.
    The only question then is what order you put everything in.
    """
    import itertools as it
    from collections import Counter

    ret = []

    for ln in N:
        best = float(0)
        c = Counter(ln)
        for perm in it.permutations(c.keys()):
            proposal = it.chain.from_iterable(it.repeat(k, c[k]) for k in perm)
            dist = simulate_naive(proposal)
            if dist != best:
                debug(ln, "".join(proposal), dist)
            best = max(dist, best)
        ret.append(best)
        debug(ln, best)
    debug(ret)
    debug(distance.cache_info())
    return ret[-1]


if __name__ == "__main__":
    print("--- Day 2 Part 1 ---")
    print(r1 := p1())
    print("\n--- Day 2 Part 2 ---")
    print(p2())
