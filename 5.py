from utils import debug, files
from enum import Enum, auto
from dataclasses import dataclass
import re
import itertools as it
from functools import reduce
import sys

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


def special_execute(stack, button):
    result = execute(stack, button)

    if len(result) <= 4:
        return result
    return stack


def _execute_in_thread(comb):
    result = int(reduce(special_execute, comb, "0"))
    # debug(result, "".join(map(repr, comb)))
    print(result, "".join(map(repr, comb)), file=sys.stderr, flush=True)  # flush!
    return result


def p2():
    from concurrent.futures import ProcessPoolExecutor, as_completed

    seen = set()

    __magic_safety_max =10

    with ProcessPoolExecutor(max_workers=4) as executor:
        futures = []
        for r in range(__magic_safety_max):
            for comb in it.product(BTNS, repeat=r):
                futures.append(executor.submit(_execute_in_thread, comb))

        for f in as_completed(futures, timeout=5):
            seen.add(int(f.result()))

    return sum(seen)


if __name__ == "__main__":
    print("--- Day 5 Part 1 ---")
    print(r1 := p1())
    print("\n--- Day 5 Part 2 ---")
    print(p2())
