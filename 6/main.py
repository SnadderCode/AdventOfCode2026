from pathlib import Path
from queue import Queue

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

adjMap = {}

with open(filepath) as file:
    
    for line in file:
        splitted_line = line.strip().split("-")
        n = splitted_line[0]
        
        edges = splitted_line[1].split(",")
        
        if n not in adjMap:
            adjMap[n] = []
            
        for edge in edges:
            
            if edge not in adjMap:
                adjMap[edge] = []
                
            if edge not in adjMap[n]:
                adjMap[n].append(edge)
                adjMap[edge].append(n)

def find_corner(adjMap):
    for k,v in adjMap.items():
        if len(v) > 2:
            continue
        return k

def find_border_id(adjMap):
    start = find_corner(adjMap)
    
    q = Queue()

    start = find_corner(adjMap)

    q.put(start)

    idSeen = [start]

    while not q.empty():
        id = q.get()
        
        edges = adjMap[id]
        
        for edgeId in edges:
            if edgeId in idSeen:
                continue
            
            if len(adjMap[edgeId]) <= 3:
                idSeen.append(edgeId)
                q.put(edgeId)
                break
            
    return idSeen
    
def remove_border(adjMap):
    borderIds = find_border_id(adjMap)
    
    for id in borderIds:
        remove_id(adjMap, id)

def remove_id(adjMap, id):
    a = adjMap[id]
    
    for id2 in a:
        adjMap[id2].remove(id)
    
    adjMap.pop(id)
    
def find_center(adjMap):
    map = adjMap.copy()
    while len(map.keys()) > 1:
        remove_border(map)
    return list(map.keys())[0]

print(find_center(adjMap))