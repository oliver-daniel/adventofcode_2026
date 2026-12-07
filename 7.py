from utils import debug, files
from typing import Literal, cast
from dataclasses import dataclass

N = files.read(7).splitlines()

NODES: dict[str, "Node"] = {}


@dataclass
class Node:
    _id: str
    op: Literal["fixed", "translate", "between"]
    args: list[tuple[int, int] | str]

    def evaluate(self) -> tuple[int, int]:
        match self.op:
            case "fixed":
                return cast(tuple[int, int], self.args[0])
            case "translate":
                (dx, dy), other_id = self.args
                other_node = NODES[other_id]

                x, y = other_node.evaluate()
                return (x + dx, y + dy)
            case "between":
                a, b = map(NODES.__getitem__, cast(list[str], self.args))
                ax, ay = a.evaluate()
                bx, by = b.evaluate()

                return ((ax + bx) // 2, (ay + by) // 2)


for ln in N:
    _id, *tokens = ln.split(" ")
    if _id in NODES:
        debug(f'{_id=} already seen')
    if "at" in tokens:
        x, y = map(int, tokens[-1].split(","))
        NODES[_id] = Node(_id, "fixed", [(x, y)])
    elif "from" in tokens:
        x, y = map(int, tokens[1].split(","))
        other_id = tokens[-1]
        NODES[_id] = Node(_id, "translate", [(x, y), other_id])
    else:
        assert "between" in tokens
        other_a = tokens[-3]
        other_b = tokens[-1]
        NODES[_id] = Node(_id, "between", [other_a, other_b])


def _(_id):
    return ",".join(map(str, NODES[_id].evaluate()))


def p1():
    return _("SHOVEL")


def p2():
    return _("X")


if __name__ == "__main__":
    print("--- Day 7 Part 1 ---")
    print(r1 := p1())
    print("\n--- Day 7 Part 2 ---")
    print(p2())
