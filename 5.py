from utils import debug, files
from enum import Enum, auto
from dataclasses import dataclass
import re
import itertools as it
from functools import reduce, lru_cache
from typing import Literal

N = files.read(5).split()


class Op(Enum):
    APD = auto()  # append
    MUL = auto()
    DIV = auto()
    RPL = auto()
    OCT = auto()
    DEL = auto()  # delete

    def __repr__(self):
        return self.name


@dataclass
class Button:
    op: Op
    args: list[str]
    _repr: str

    def __repr__(self):
        return self._repr

    def __hash__(self):
        return hash((self.op, tuple(self.args)))


PARSE_RE = re.compile(r"\[(?P<l>\d+)?(?P<op>[a-z*/\->]+)?(?P<r>\d+)?\]")

BTNS = []

for ln in N:
    parsed = re.match(PARSE_RE, ln)
    op: Op = None
    args: list[str] = []

    match parsed["op"]:
        case None:
            op = Op.APD
            args = [parsed["l"]]
        case "*":
            op = Op.MUL
            args = [parsed["r"]]
        case "/":
            op = Op.DIV
            args = [parsed["r"]]
        case "->":
            op = Op.RPL
            args = [parsed["l"], parsed["r"]]
        case "oct":
            op = Op.OCT
        case "bksp":
            op = Op.DEL

    BTNS.append(Button(op, args, ln))


def execute(stack: str, button: Button) -> str:
    match button.op:
        case Op.APD:
            return stack + str(button.args[0])
        case Op.MUL:
            return str(int(stack) * int(button.args[0]))
        case Op.DIV:
            return str(int(stack) // int(button.args[0]))
        case Op.RPL:
            return stack.replace(*button.args)
        case Op.OCT:
            return format(int(stack), "o")
        case Op.DEL:
            return stack[:-1] or "0"

    assert False


def p1():
    seen = set()

    for r in range(4):
        for comb in it.product(BTNS, repeat=r):
            result = int(reduce(execute, comb, "0"))
            debug(result, "".join(map(repr, comb)))
            seen.add(result)

    return sum(seen)


@lru_cache(maxsize=2**24)
def special_execute(stack, button):
    result = execute(stack, button)

    if len(result) <= 4:
        return result
    return stack


def p2():
    seen = {"0"}
    queue: list[tuple[str, Button | Literal["__init__"]]] = [("0", "__init__")]

    while queue:
        debug(len(queue))
        stack, op = queue.pop()

        result = str(int(special_execute(stack, op) if op != "__init__" else stack))
        seen.add(result)

        buttons_to_add = []
        for btn in BTNS:
            hyp_res = str(int(special_execute(result, btn)))
            if hyp_res == result:
                debug("skipping; unchanged", hyp_res)
                continue
            elif hyp_res in seen:
                debug("skipping; seen", hyp_res)
                continue

            buttons_to_add.append((result, btn))

        debug(f"adding {len(buttons_to_add)} to queue")
        queue.extend(buttons_to_add)

    debug(special_execute.cache_info())
    return sum(map(int, seen))


if __name__ == "__main__":
    print("--- Day 5 Part 1 ---")
    print(r1 := p1())
    print("\n--- Day 5 Part 2 ---")
    print(p2())
