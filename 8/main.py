from pathlib import Path

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

with open(filepath) as file:
    
    seed = file.readline().strip().split(" ")[1]
    password_start = int(file.readline().strip().split(" ")[2])
    password_length = int(file.readline().strip().split(" ")[2])
    
def find_password(seed, password_start, password_length):
    
    password_string = seed
    
    i = 0
    size = 1
    
    while len(password_string) < password_start + password_length:
        
        for j in range(i+size - 1, i-1, -1):
            password_string += password_string[j]

        i += 1
        size += 1

        
    return password_string

password = find_password(seed, password_start, password_length)

print(password[password_start-1:password_start+password_length-1])
    
    
    
    
