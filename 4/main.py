from pathlib import Path

TEST = False

filepath = Path(__file__).parent / ("datatest.txt" if TEST else "data.txt")

barcodes = []

colors = ["r", "o", "y","g","b","v"]

with open(filepath) as file:
    
    for line in file:
        barcodes.append(line.strip())

def find_number_of_instructions(damaged_barcode):
    
    n = len(damaged_barcode)
    
    for size in range(1,n):
        barcode = ["?"] * size

        l = 0
        
        isValid = True

        for i in range(n):
            if (damaged_barcode[i] != "?"):  
                if barcode[l] == "?":
                    barcode[l] = damaged_barcode[i]
                elif barcode[l] != damaged_barcode[i]:
                    isValid = False
                    break
            l = (l + 1) % size
            
        if isValid:
            return size
    return n

print(sum(find_number_of_instructions(barcode) for barcode in barcodes))