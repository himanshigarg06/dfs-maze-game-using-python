def get_neighbors(r, c):
    return [
        (r - 1, c),
        (r + 1, c),
        (r, c - 1),
        (r, c + 1),
    ]

def in_bounds(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0])

def dfs_solve(grid, start, end):
    stack = [(start, [start])]
    visited = {start}

    while stack:
        (r, c), path = stack.pop()

        if (r, c) == end:
            return path

        for nr, nc in get_neighbors(r, c):
            if not in_bounds(grid, nr, nc):
                continue
            if (nr, nc) in visited:
                continue
            if grid[nr][nc] == "#":
                continue

            visited.add((nr, nc))
            stack.append(((nr, nc), path + [(nr, nc)]))

    return None

def path_to_directions(path):
    directions = []
    for (r1, c1), (r2, c2) in zip(path, path[1:]):
        if r2 == r1 - 1: directions.append("U")
        elif r2 == r1 + 1: directions.append("D")
        elif c2 == c1 - 1: directions.append("L")
        elif c2 == c1 + 1: directions.append("R")
    return directions