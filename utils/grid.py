import itertools as it


def neighbors(G, i, j, include_coords=False, include_deltas=False) -> list[list]:
    h = len(G)
    w = len(G[0])
    ret = []
    for di, dj in it.product((-1, 0, 1), repeat=2):
        if di == dj == 0:
            continue
        elif not 0 <= (i2 := i + di) < h:
            continue
        elif not 0 <= (j2 := j + dj) < w:
            continue

        value = [G[i2][j2]]
        if include_coords:
            value.append((i2, j2))
        if include_deltas:
            value.append((di, dj))
        ret.append(value)

    return ret
