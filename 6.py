from utils import debug, files
from dataclasses import dataclass, field
from math import sqrt

N = files.read(6).splitlines()


@dataclass
class Node:
    _id: int
    connections: set[Node] = field(default_factory=set)

    def __hash__(self):
        return hash(self._id)

    def __repr__(self):
        return f"[{self._id}]"

    @property
    def is_corner(self):
        return len(self.connections) == 2

    def is_edge(self):
        return len(self.connections) == 3


NODES: dict[int, Node] = dict()


def _(_id):
    if _id not in NODES:
        NODES[_id] = Node(_id)

    return NODES[_id]


for ln in N:
    source, dests = ln.split("-")
    source = int(source)
    dests = map(int, dests.split(","))

    for dest in dests:
        _(source).connections.add(_(dest))
        NODES[dest].connections.add(NODES[source])

SIDE_LENGTH = int(sqrt(len(NODES)))
debug(f"{SIDE_LENGTH=}")


def p1():
    # from collections import defaultdict
    corners = [node for node in NODES.values() if node.is_corner]

    dists = {node: float("inf") for node in NODES.values()}

    for node in corners:
        dists[node] = 0

    q = {*corners}
    seen = set()

    # I'm not sure why SIDE_LENGTH // 2 + 1 gives the wrong answer
    for i in range(1, SIDE_LENGTH):
        seen.update(q)
        debug(q)

        # new_q = [
        #     conn for conn in node.connections for node in q
        #     if conn not in seen
        # ]
        new_q = set()
        for node in q:
            new_q.update(node.connections - seen)

        for node in new_q:
            dists[node] = min(dists[node], i)

        q = new_q

    return max(dists, key=dists.get)._id


def p2():
    pass


if __name__ == "__main__":
    print("--- Day 6 Part 1 ---")
    print(r1 := p1())
    print("\n--- Day 6 Part 2 ---")
    print(p2())
