from pathlib import Path

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

forest = []

with open(filepath) as file:
    
    for l in file:
        row = []
        for c in l.strip():
            row.append(True if c == "#" else False)
        forest.append(row)
        
n = len(forest)

total_squares = 0

for i in range(n):
    for j in range(n):
        
        if not forest[i][j]:
            continue
        
        k = 1
        
        while (i+k < n and j+k < n):
            if (not forest[i+k][j] or not forest[i][j+k] or not forest[i+k][j+k]):
                k += 1
            else:
                k += 1
                total_squares += 1
print(total_squares)