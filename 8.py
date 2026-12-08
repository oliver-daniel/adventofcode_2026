from utils import debug, files
import itertools as it

N = files.read(8).splitlines()

seed, start, length = map(lambda ln: ln.split(": ")[-1], N)
start, length = map(int, (start, length))


def p1():
    def pwd_gen(seed):
        curr = seed
        for i in it.count():
            new_substr_rev = "".join(curr[j % len(curr)] for j in range(i, 2 * i + 1))[
                ::-1
            ]
            debug(f"{i=} {new_substr_rev=}")
            curr += new_substr_rev
            yield curr

    # naive attempt
    generator = pwd_gen(seed)
    curr = ""
    target_len = start + length + 1
    while len(curr) < target_len:
        curr = next(generator)
        # debug(f"{curr=}")

    return curr[start - 1 : start - 1 + length]


def p2():
    pass


if __name__ == "__main__":
    print("--- Day 8 Part 1 ---")
    print(r1 := p1())
    print("\n--- Day 8 Part 2 ---")
    print(p2())


"""
01234
012340
01234021
01234021432
012340214322043

oh boy.

thought is *just* to track the offsets/slices, then only recursively
calculate exactly the seeds I need. In which case:

i=1: [0, 1, -1]
i=2: [0, 1, -1], [1, 3, -1]
i=3: [0, 1, -1], [1, 3, -1], [2, 5, -1], ...
"""
