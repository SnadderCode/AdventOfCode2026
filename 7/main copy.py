from pathlib import Path
import numpy as np
import sympy as sp

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

symbols = set()
equations = []


def getPosFromString(s):
    return tuple(map(int, s.split(",")))


def getPoint(name):
    x, y = sp.symbols(f"{name}x {name}y")
    symbols.update([x, y])
    return x, y


with open(filepath) as file:

    for line in file:
        splitted_line = line.strip().split()

        if not splitted_line:
            continue

        name = splitted_line[0]
        code = splitted_line[2]

        x1, y1 = getPoint(name)

        if code == "at":

            pos = getPosFromString(splitted_line[3])

            equations.extend([
                sp.Eq(x1, pos[0]),
                sp.Eq(y1, pos[1])
            ])

        elif code == "between":

            x2, y2 = getPoint(splitted_line[3])
            x3, y3 = getPoint(splitted_line[5])

            equations.extend([
                sp.Eq(x1, (x2 + x3) / 2),
                sp.Eq(y1, (y2 + y3) / 2)
            ])

        else:

            pos = getPosFromString(code)

            x2, y2 = getPoint(splitted_line[4])

            equations.extend([
                sp.Eq(x1, x2 + pos[0]),
                sp.Eq(y1, y2 + pos[1])
            ])


print("Finished reading")

sol = sp.solve(equations, list(symbols), dict=True)

if not sol:
    print("No solution found")
else:
    for solution in sol:
        points = {}

        for symbol, value in solution.items():
            name = str(symbol)[:-1]
            axis = str(symbol)[-1]

            points.setdefault(name, {})[axis] = value

        for name, pos in sorted(points.items()):
            x = pos.get("x", "?")
            y = pos.get("y", "?")

            print(f"{name:10} -> ({x}, {y})")