from utils import debug, files
from dataclasses import dataclass
import itertools as it
from operator import attrgetter
from collections import defaultdict


@dataclass
class Node:
    id: int
    y: int
    x: int

    @property
    def tup(self):
        return (self.y, self.x)

    def __repr__(self):
        return f"{self.tup}"


SCENARIOS = files.read(3).split("\n\n")


def setup_scenario(chunk: str):
    N = chunk.splitlines()
    H = len(N)
    W = len(N[0])

    nodes: list[Node] = []
    _id = 0

    for i, j in it.product(range(H), range(W)):
        if N[i][j] == "#":
            nodes.append(Node(_id, i, j))

            _id += 1

    return nodes


def p1():
    # only one scenario in practice, but setup this way for the test cases.
    ret = []
    for scen_i, chunk in enumerate(SCENARIOS):
        # Note: guaranteed to be in lexical order, which we're relying on here.
        node_list = setup_scenario(chunk)
        node_map = set(map(attrgetter("tup"), node_list))

        t = 0

        for row, nodes in it.groupby(node_list, key=attrgetter("y")):
            for hyp_ul, hyp_ur in it.combinations(nodes, r=2):
                side_len = hyp_ur.x - hyp_ul.x
                hyp_bl = (hyp_ul.y + side_len, hyp_ul.x)
                hyp_br = (hyp_ul.y + side_len, hyp_ul.x + side_len)

                if hyp_bl not in node_map or hyp_br not in node_map:
                    continue

                t += 1
        ret.append(t)
        debug(f"Scenario {scen_i}: {t=}")

    return ret[-1]


def p2():
    ret = []
    for scen_i, chunk in enumerate(SCENARIOS):

        debug(f"--- Scenario {scen_i} ---")
        node_list = setup_scenario(chunk)
        node_map = set(map(attrgetter("tup"), node_list))

        t = 0
        by_slope: dict[tuple[int, int], list[Node]] = defaultdict(list)

        for hyp_ul, hyp_ur in it.combinations(node_list, r=2):
            dy = hyp_ur.y - hyp_ul.y
            dx = hyp_ur.x - hyp_ul.x

            # force top edge to be at most down and to the right
            if dy < 0 or dx <= 0:
                continue

            by_slope[dy, dx].append((hyp_ul, hyp_ur))

        for (dy, dx), candidate_edges in by_slope.items():
            if len(candidate_edges) < 2:
                continue

            flat_nodes = it.chain.from_iterable(candidate_edges)
            node_map = set(map(attrgetter("tup"), flat_nodes))

            for ul, ur in candidate_edges:
                rot_clockwise = (dx, -dy)
                hyp_dy, hyp_dx = rot_clockwise

                hyp_bl = (ul.y + hyp_dy, ul.x + hyp_dx)
                hyp_br = (ul.y + hyp_dy + dy, ul.x + hyp_dx + dx)
                # debug(f'Have {ul}, {ur} --> {dy, dx}; looking for {hyp_bl}')

                if hyp_bl in node_map and hyp_br in node_map:
                    debug(f"Match found! {ul} {ur} {hyp_bl} {hyp_ur}")
                    t += 1

        ret.append(t)

    return ret[-1]


if __name__ == "__main__":
    print("--- Day 3 Part 1 ---")
    print(r1 := p1())
    print("\n--- Day 3 Part 2 ---")
    print(p2())
