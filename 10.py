from utils import debug, files, grid, path
import itertools as it
from dataclasses import dataclass, field

N = [chunk.splitlines() for chunk in files.read(10).split("\n\n")]

Point = tuple[int, int]


@dataclass
class Robot:
    posn: Point
    domain: set[Point] = field(default_factory=set)
    target: Point = None
    _distances: dict[Point, int] = None

    def find_domain(self, G):
        queue = [self.posn]

        while queue:
            curr = queue.pop()

            self.domain.add(curr)

            for neighbor, coords in grid.neighbors(
                G, *curr, include_coords=True, include_diagonals=False
            ):
                if neighbor not in ".S":
                    continue
                elif coords in self.domain:
                    continue

                queue.append(coords)

    def shortest_to_target(self, G):
        if not self._distances:

            def neighbor_fn(_, i, j):
                return [
                    coord
                    for _value, coord in grid.neighbors(
                        G, i, j, include_coords=True, include_diagonals=False
                    )
                    if coord in self.domain
                ]

            self._distances = path.dijkstras(
                self.domain, self.posn, neighbors_fn=neighbor_fn
            )

        return self._distances[self.target]


def p1():
    t = 1
    for scen_i, scenario in enumerate(N):
        debug(f"--- Scenario {scen_i} ---")
        H = len(scenario)
        W = len(scenario[0])

        robots: list[Robot] = []
        targets = []

        for i, j in it.product(range(H), range(W)):
            if (c := scenario[i][j]) == "@":
                robots.append(Robot((i, j)))
                robots[-1].find_domain(scenario)

            elif c == "S":
                targets.append((i, j))

        # proven invariant: each robot starts with exactly one target
        subtotal = 0
        for i, robot in enumerate(robots):
            robot.target = next(filter(robot.domain.__contains__, targets))

            debug(
                f"Robot {i}: shortest_distance={(res := robot.shortest_to_target(scenario))}"
            )
            subtotal += res
        t *= subtotal

    return t


def p2():
    pass


if __name__ == "__main__":
    print("--- Day 10 Part 1 ---")
    print(r1 := p1())
    print("\n--- Day 10 Part 2 ---")
    print(p2())
