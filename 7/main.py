from pathlib import Path
from queue import Queue

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

instructions = []

def getPosFromString(s):
    return tuple(map(lambda x: int(x), s.split(",")))

with open(filepath) as file:
    
    for line in file:
        splitted_line = line.strip().split(" ")
        name = splitted_line[0]
        
        code = splitted_line[2]    
        
        if code == "at":
            instruction = ["at", name, getPosFromString(splitted_line[3])] # Code - Name - Pos
        elif code == "between":
            instruction = ["between", name, splitted_line[3], splitted_line[5]] # Code - Name - Name1 - Name2
        else:
            instruction = ["from", name, splitted_line[4], getPosFromString(splitted_line[2])] # Code - Name - from - pos
            
        instructions.append(instruction)  

def add_two_pos_together(pos1, pos2):
    return (pos1[0] + pos2[0],pos1[1] + pos2[1]) 

def find_middle_pos_between_two_points(pos1, pos2):
    pos = add_two_pos_together(pos1, pos2)
    return (pos[0]/2,pos[1]/2) 

from queue import Queue

def convert_list_to_queue(array):
    q = Queue()
    for element in array:
        q.put(element)
    return q

def find_all_location_names(instructions):
    names = set()
    
    for instruction in instructions:
        names.add(instruction[1])
        if instruction[0] in ["from", "between"]:
            names.add(instruction[2])
        elif instruction[0] == "between":
            names.add(instruction[2])
            names.add(instruction[3])
    return names

def find_group_location(instructions):
    location_names = find_all_location_names(instructions)

    groups = [{name} for name in location_names]

    for instruction in instructions:
        
        if instruction[0] == "from":
            locations = {instruction[1], instruction[2]}

        elif instruction[0] == "between":
            locations = {instruction[1], instruction[2], instruction[3]}

        else:
            continue


        # Finn gruppene som inneholder lokasjonene
        matching_groups = [
            group for group in groups
            if group & locations
        ]

        # Merge gruppene
        merged_group = set()
        for group in matching_groups:
            merged_group.update(group)
            groups.remove(group)

        groups.append(merged_group)
        
    

    return groups

def get_locations_that_include(instructions, locations_to_remove):
    return [
        instruction for instruction in instructions
        if any(location in locations_to_remove for location in instruction[1:])
    ]
    
def find_all_relevant_instructions(instructions, startName):
    groups = find_group_location(instructions)
    
    for group in groups:
        if startName in group:
            return get_locations_that_include(instructions, group)
            
def find_location_map(instructions, pos):
    locations_map = {}
    
    relevant_list = find_all_relevant_instructions(instructions, pos)
    
    q = convert_list_to_queue(relevant_list)
    while not q.empty():
        instruction = q.get()
            
        if instruction[0] == "between" and instruction[2] in locations_map and instruction[3] in locations_map:
            locations_map[instruction[1]] = find_middle_pos_between_two_points(locations_map[instruction[2]], locations_map[instruction[3]])
        elif instruction[0] == "from" and instruction[2] in locations_map:
            locations_map[instruction[1]] = add_two_pos_together(locations_map[instruction[2]], instruction[3])  
        elif instruction[0] == "at":
            locations_map[instruction[1]] = instruction[2]
        else:
            q.put(instruction)

    
    return locations_map

pos = "SHOVEL"

locations = find_location_map(instructions, pos)

print(locations[pos])
        