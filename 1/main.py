from pathlib import Path

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

frequency = {}

with open(filepath) as file:
    
    for l in file:
        n = int(l)
        
        frequency[n] = frequency.get(n, 0) + 1

frequency = sorted(frequency.items(), key=lambda x : x[1])

min_product = 1
max_product = 1

for i in range(3):
    min_product *= frequency[i][0]
    max_product *= frequency[- i - 1][0]

print("Min product:", min_product)
print("Max product:", max_product)