from pathlib import Path

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

with open(filepath) as file:

    broken_circuit = list(list(line.strip()) for line in file)

circuit = [row[:] for row in broken_circuit]

base_print_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


connections = {
    "|": {"U", "D"},
    "-": {"L", "R"},
    "F": {"R", "D"},
    "7": {"L", "D"},
    "L": {"U", "R"},
    "J": {"U", "L"},
}

directions = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1),
}

opposite = {
    "U": "D",
    "D": "U",
    "L": "R",
    "R": "L",
}

def calculate_print_time(circuit, base_print_times):
    return sum(
        base_print_times[circuit[i][j]] * (1 + i + j*1000)
        for i in range(len(circuit[0]))
        for j in range(len(circuit))
        if circuit[i][j] in base_print_times
    )

def deduce_tile(circuit, i, j, n, m, connections, directions, opposite):

    required = set()
    forbidden = set()

    for direction, (di, dj) in directions.items():
        ni, nj = i + di, j + dj

        if not (0 <= ni < n and 0 <= nj < m):
            forbidden.add(direction)
            continue

        neighbor = circuit[ni][nj]

        if neighbor == "#":
            forbidden.add(direction)

        elif neighbor in connections:
            if opposite[direction] in connections[neighbor]:
                required.add(direction)
            else:
                forbidden.add(direction)

    possible_tiles = [
        tile for tile, tile_connections in connections.items()
        if required <= tile_connections
        and not (forbidden & tile_connections)
    ]

    if len(possible_tiles) == 1:
        circuit[i][j] = possible_tiles[0]

    return circuit


def deduce_traces(circuit, connections, directions, opposite):

    n = len(circuit)
    m = len(circuit[0])

    changed = True

    while changed:
        changed = False

        for i in range(n):
            for j in range(m):
                
                if circuit[i][j] != ".":
                    continue

                before = circuit[i][j]
                deduce_tile(circuit, i, j, n, m, connections, directions, opposite)

                if circuit[i][j] != before:
                    changed = True

    return circuit
            
def print_circuit(circuit):
    for row in circuit:
        print(" ".join(row))
        
deduced_circuit = deduce_traces(broken_circuit, connections, directions, opposite)

n = calculate_print_time(deduced_circuit , base_print_times)

print(n)