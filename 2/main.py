from pathlib import Path

TEST = False

filepath = Path(__file__).parent / "data.txt"

data = "roygbv"

with open(filepath) as file:
    
    for l in file:
        program = l

if (TEST):
    program = "obbvb"
        
dist = {}

n = len(data)

for i in range(n):
    for j in range(n):
        if i > j:
            d = n - (i + 1) + j + 1
        elif i == j:
            d = n
        else:
            d = j - i
        dist[(data[i], data[j])] = d

def find_distance(program, dist):
    d = dist[("r", program[0])]
    for i in range(1,len(program)):
        d += dist[(program[i - 1], program[i])]
    return d
        
print(find_distance(program, dist))
    
    
    
        
        