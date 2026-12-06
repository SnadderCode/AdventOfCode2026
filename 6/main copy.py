from pathlib import Path
from queue import Queue
import numpy as np

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

adjMap = {}

with open(filepath) as file:

    for line in file:
        splitted_line = line.strip().split("-")
        n = splitted_line[0]

        edges = splitted_line[1].split(",")

        if n not in adjMap:
            adjMap[n] = set()

        for edge in edges:

            if edge not in adjMap:
                adjMap[edge] = set()

            if edge not in adjMap[n]:
                adjMap[n].add(edge)
                adjMap[edge].add(n)


def find_corner(adjMap):
    for k, v in adjMap.items():
        if len(v) > 2:
            continue
        return k


def find_border_id(adjMap):
    start = find_corner(adjMap)

    q = Queue()

    start = find_corner(adjMap)

    q.put(start)

    idSeen = [start]

    corners = [start]

    while not q.empty():
        id = q.get()

        edges = adjMap[id]

        for edgeId in edges:
            if edgeId in idSeen:
                continue

            if len(adjMap[edgeId]) <= 2:
                corners.append(edgeId)

            if len(adjMap[edgeId]) <= 3:
                idSeen.append(edgeId)
                q.put(edgeId)
                break
    return idSeen, corners


def find_side_length(borderIds, cornerIds):

    n = len(borderIds)

    for i in range(n):
        if borderIds[i] != cornerIds[1]:
            continue
        return i + 1


def add_values_to_grid(grid, borderIds, depth_level):

    n = len(grid)
    idx = 0

    # Top
    for i in range(depth_level, n - depth_level):
        grid[depth_level][i] = borderIds[idx]
        idx += 1

    # Right
    for i in range(depth_level + 1, n - depth_level):
        grid[i][n - 1 - depth_level] = borderIds[idx]
        idx += 1

    # Bottom
    for i in range(n - 2 - depth_level, depth_level - 1, -1):
        grid[n - 1 - depth_level][i] = borderIds[idx]
        idx += 1

    # Left
    for i in range(n - 2 - depth_level, depth_level, -1):
        grid[i][depth_level] = borderIds[idx]
        idx += 1

    return grid


def remove_border(adjMap, borderIds):
    for id in borderIds:
        remove_id(adjMap, id)


def remove_id(adjMap, id):
    a = adjMap[id]

    for id2 in a:
        adjMap[id2].remove(id)

    adjMap.pop(id)


def rotate_array_to_start_corner(borderIds, start_corner):
    idx = borderIds.index(start_corner)
    return borderIds[idx:] + borderIds[:idx]


def reverse_array_direction(borderIds):
    return [borderIds[0]] + borderIds[:0:-1]


def find_grid(adjMap):

    adjMapCopy = adjMap.copy()

    depth = 0

    idSeen, corners = find_border_id(adjMap)

    side_length = find_side_length(idSeen, corners)

    grid = [[""]*side_length for _ in range(side_length)]

    add_values_to_grid(grid, idSeen, depth)

    remove_border(adjMap, idSeen)

    depth += 1

    while len(adjMap.keys()) > 1:
        idSeen, corners = find_border_id(adjMap)

        cornerVertices = adjMapCopy[grid[depth - 1][depth]]

        for vertice in cornerVertices:
            if vertice not in corners:
                continue
            idx = corners.index(vertice)
            idSeen = rotate_array_to_start_corner(idSeen, corners[idx])

        cornerVertices2 = adjMapCopy[grid[depth - 1][depth+1]]

        for vertice in cornerVertices2:
            if vertice not in idSeen:
                continue
            idx = idSeen.index(vertice)

            if idx == 1:
                continue
            idSeen = reverse_array_direction(idSeen)

        add_values_to_grid(grid, idSeen, depth)

        remove_border(adjMap, idSeen)

        depth += 1

    add_values_to_grid(grid, list(adjMap.keys()), depth)

    return grid


def print_grid(grid):
    for row in grid:
        print(" ".join(str(element).ljust(4) for element in row))


def find_indexes(grid):

    indexes = [None] * 3

    n = len(grid)
    for i in range(n):
        for j in range(n):
            if grid[i][j] == "1":
                indexes[0] = (i, j)
            elif grid[i][j] == "2":
                indexes[1] = (i, j)
            elif grid[i][j] == "3":
                indexes[2] = (i, j)
    return indexes


def find_index_of(grid, num):

    n = len(grid)
    for i in range(n):
        for j in range(n):
            if grid[i][j] == num:
                return (i, j)


def dist(p1, p2):
    s = 0
    for i in range(2):
        s += (p1[i] - p2[i]) ** 2
    return s ** (0.5)


def trilaterate_2d(p1, r1, p2, r2, p3, r3):
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3

    A = np.array([
        [2 * (x2 - x1), 2 * (y2 - y1)],
        [2 * (x3 - x1), 2 * (y3 - y1)]
    ])

    B = np.array([
        r1**2 - r2**2 - x1**2 + x2**2 - y1**2 + y2**2,
        r1**2 - r3**2 - x1**2 + x3**2 - y1**2 + y3**2
    ])

    return np.linalg.solve(A, B)


def find_center_coordinate(adjMap):
    grid = find_grid(adjMap)

    positions = [(47, 30), (29, 59), (56, 35)]
    positionsIndex = find_indexes(grid)

    point = find_index_of(grid, "2026")

    distances = []
    for indexPosition in positionsIndex:
        distances.append(dist(point, indexPosition))
    return trilaterate_2d(positions[0], distances[0], positions[1], distances[1], positions[2], distances[2])


print(find_center_coordinate(adjMap))
