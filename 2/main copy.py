from pathlib import Path

TEST = False

filepath = Path(__file__).parent / "data.txt"

pattern = "roygbv"
program = "rybryb"

if (not TEST):
    with open(filepath) as file:
        
        for l in file:
            program = l
            
def distance_graph(pattern):
    n = len(pattern)
    dist = {}
    for i in range(n):
        for j in range(n):
            if i > j:
                d = n - (i + 1) + j + 1
            elif i == j:
                d = n
            else:
                d = j - i
            dist[(pattern[i], pattern[j])] = d
    return dist

def frequency_graph(program):
    counters = {}

    for c in program:
        if c not in counters:
            counters[c] = 0
        counters[c] += 1
    return counters

def get_longest_unique_path_distance(distance, path_taken, choices = [], d = 0):
    if (not choices): return d
    b = 0
    for i in range(len(choices)):
        c = distance[path_taken[-1], choices[i]]
        b = max(get_longest_unique_path_distance(distance, path_taken + [choices[i]], choices[:i] + choices[i+1:], d + c), b)
    return b

def get_repeating_path_distance(start, counters, pattern):
    n = len(pattern)
    d = n if (start in counters) else 0
    for v in counters.values():
        d += (v-1)*n
    return d
        
def find_longest_path_distance(program, pattern):
    distance = distance_graph(pattern)
    counters = frequency_graph(program)
    
    start = "r"
    
    
    d1 = get_repeating_path_distance(start, counters, pattern)
    
    choices = list(counters.keys())
    choices.remove(start)
    
    d2 = get_longest_unique_path_distance(distance, [start], choices)
    
    return d1 + d2
    
print(find_longest_path_distance(program, pattern))


    
    
    
        
        