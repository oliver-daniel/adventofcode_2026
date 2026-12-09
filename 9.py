from utils import debug, files, grid
import itertools as it
from enum import Enum
import typing
from functools import lru_cache

N = files.read(9).splitlines()
H = len(N)
W = len(N[0])


class Dirn(Enum):
    UP = (-1, 0)
    RIGHT = (0, 1)
    DOWN = (1, 0)
    LEFT = (0, -1)

    @classmethod
    def opposite(cls, dirn: Dirn):
        keys = [member for member in Dirn]
        idx = keys.index(dirn)
        return keys[(idx + 2) % len(keys)]


# explicitly omitting .
TileType = typing.Literal["#", "|", "-", "F", "7", "L", "J"]

LOOKUP: dict[TileType, set[Dirn]] = {
    "|": {Dirn.UP, Dirn.DOWN},
    "-": {Dirn.LEFT, Dirn.RIGHT},
    "F": {Dirn.DOWN, Dirn.RIGHT},
    "7": {Dirn.DOWN, Dirn.LEFT},
    "L": {Dirn.UP, Dirn.RIGHT},
    "J": {Dirn.UP, Dirn.LEFT},
}


SCORE_LOOKUP: dict[TileType, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def valid_neighbors(G, i, j):
    """At a given `.` tile, check for on-grid neighbors that can appropriately reciprocate a trace."""
    ret = set()
    for value, delta in grid.neighbors(G, i, j, include_deltas=True):
        # skip corners
        if abs(sum(delta)) != 1:
            continue
        # debug(value, delta)

        if value == "." or (
            value in LOOKUP
            and any(delta == Dirn.opposite(dirn).value for dirn in LOOKUP[value])
        ):
            # debug(f"({i}, {j}) + {delta} ok: {value=}")
            ret.add(Dirn(delta))
    return ret


def score(G):
    t = 0
    h = len(G)
    w = len(G[0])
    for i, j in it.product(range(h), range(w)):
        value = G[i][j]
        if value in ".#":
            continue
        pos_factor = 1 + (1 * i) + (1000 * j)
        t += SCORE_LOOKUP[value] * pos_factor

    return t


def _pp(G):
    return "\n".join("".join(ln) for ln in G)


def p1():
    curr = [list(ln) for ln in N]
    for _round in it.count():
        change_made = False
        for i, j in it.product(range(H), range(W)):
            value = curr[i][j]
            if value != ".":
                continue

            neighbors = valid_neighbors(curr, i, j)
            if len(neighbors) < 2:
                debug(f"{(i, j)} can't deduce: n_neighbors={len(neighbors)}")
                continue

            tile_candidates = [k for k, v in LOOKUP.items() if neighbors >= v]
            new_tile = None

            if len(tile_candidates) == 1:
                new_tile = tile_candidates[0]
            if len(tile_candidates) > 1:
                # next: see if one of the candidates is obviously best
                # (i.e,)

                best_cands = [
                    cand
                    for cand in tile_candidates
                    if all(
                        curr[i + di][j + dj] != "."
                        for di, dj in (dirn.value for dirn in LOOKUP[cand])
                    )
                ]

                debug(f"{(i, j)} {best_cands=}")

                if len(best_cands) != 1:
                    debug(f"{(i, j)} can't deduce: too many candidates")
                    continue

                new_tile = best_cands[0]

            # new_tile = next(k for k, v in LOOKUP.items() if neighbors >= v)
            debug(f"{(i, j)} can deduce! {neighbors=} --> {new_tile}")
            curr[i][j] = new_tile
            change_made = True

        if not change_made:
            # if no changes made, we're done
            debug(_pp(curr))
            return score(curr)


def p2():
    pass


if __name__ == "__main__":
    print("--- Day 9 Part 1 ---")
    print(r1 := p1())
    print("\n--- Day 9 Part 2 ---")
    print(p2())
