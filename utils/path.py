import heapq
from collections import defaultdict
from utils import grid


def dijkstras(G, start, neighbors_fn=grid.neighbors, cost_fn=None):
    queue = [(0, start)]
    shortest_to = defaultdict(lambda: float("inf"))
    shortest_to[start] = 0

    if not cost_fn:
        cost_fn = lambda _node: 1

    while queue:
        cost, posn = heapq.heappop(queue)

        for neighbor in neighbors_fn(G, *posn):
            hyp_cost = cost + cost_fn(neighbor)

            if hyp_cost < shortest_to[neighbor]:
                shortest_to[neighbor] = hyp_cost
                heapq.heappush(queue, (hyp_cost, neighbor))
    return shortest_to
