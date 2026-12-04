from utils import debug, files
import itertools as it
from collections import defaultdict

N = files.read(4).splitlines()


"""
Observations:
- if K specific colours are named, the pattern must be at least K long.
- the pattern always starts at the beginning, so if we hypothesize the
pattern is of length N, we can describe each colour's position by its 
index mod N.

Naturally, if multiple remainders for the same colour, N is wrong.
We're done when every fixed colour's remainder(s) are unique.
"""


def find_disjoint_indices(ln, __magic_jumpahead=0):
    named_colours = set(it.filterfalse("?".__eq__, ln))

    # if just "?"s, break early
    if len(named_colours) == 0:
        debug(f"Early exit: all ?")
        return 1

    start = max(len(named_colours), __magic_jumpahead)

    for n in it.count(start):
        residues = defaultdict(set)
        for i, c in enumerate(ln):
            if c == "?":
                continue
            residues[c].add(i % n)
        # if every set is disjoint, we're done
        debug(n, residues)

        are_mutually_disjoint = all(
            a.isdisjoint(b) for a, b in it.combinations(residues.values(), r=2)
        )

        if are_mutually_disjoint:
            debug(f"Found! {n=}")
            return n


def p1():
    t = 0

    for scen_i, ln in enumerate(N):
        debug(f"--- Scenario {scen_i} ---")
        t += find_disjoint_indices(ln)

    return t


def p2():
    return find_disjoint_indices("".join(N), 1500)


if __name__ == "__main__":
    print("--- Day 4 Part 1 ---")
    print(r1 := p1())
    print("\n--- Day 4 Part 2 ---")
    print(p2())
