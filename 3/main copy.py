from pathlib import Path

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

forest = []

with open(filepath) as file:
    
    for line in file:
        row = []
        for c in line.strip():
            row.append(True if c == "#" else False)
        forest.append(row)
        
n = len(forest)

total_squares = 0

for i in range(n):
    for j in range(n):
        
        if not forest[i][j]:
            continue
        
        for k in range(n):
            for l in range(1,n):
                
                positions = (
                    (i+k, j+l),
                    (i+k+l, j+l-k),
                    (i+l, j-k),
                )
                
                square = True
                for (x,y) in positions:
                    
                    if (x < 0 or x >= n or y < 0 or y >= n):
                        square = False
                        break   
                    if (not forest[x][y]):
                        square = False
                        break           
                    
                if square:
                    total_squares += 1
                
print(total_squares)