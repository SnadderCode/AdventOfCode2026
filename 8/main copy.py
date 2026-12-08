from pathlib import Path

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

with open(filepath) as file:
    
    seed = file.readline().strip().split(" ")[1]
    password_start = int(file.readline().strip().split(" ")[2])
    password_length = int(file.readline().strip().split(" ")[2])
    
password_start += 100_000_000_000_000

def find_password_sizes(seed, password_start, password_length):
    l = [len(seed)]
    
    size = 1
    while l[-1] < password_start+password_length:
        l.append(l[-1] + size)
        size += 1
    return l

def find_size(idx):
    return ((8*idx-39)*(0.5) + 1) // 2
    

def find_symbol_at(seed, password_sizes, idx):
    
    if idx < len(seed):
        return seed[idx]
    
    
    
    size = 0
    while password_sizes[size] <= idx:
        size += 1
    
    diff = idx - password_sizes[size - 1] + 1
    
    previous_index = 2 * size - 1 - diff
    
    return find_symbol_at(seed, password_sizes, previous_index)


def find_password(seed, password_start, password_length):
    
    d = find_password_sizes(seed, password_start, password_length)
    
    return "".join(find_symbol_at(seed, d, i) for i in range(password_start - 1, password_start + password_length - 1))

print(find_password(seed, password_start, password_length))

