def multiply(number, n):
    return number * n
    
def add(number, n):
    return number * 10 + n
    
def divide(number, n):
    return number // n

def replace(number, a, b):
    
    if (a == 0 and number == 0):
        return b
    
    new_number = 0
    k = 0

    while number > 0:
        l = number % 10
        new_number += (b if l == a else l) * 10 ** k
        number //= 10
        k += 1
    return new_number

def oct(number):

    new_number = 0
    k = 0
    
    while number > 0:
        new_number += number % 8 * 10 ** k
        number //= 8
        k += 1
        
    return new_number

def bksp(number):
    return number // 10

def operate(option, number, inputs = None):
    if option == "add":
       return add(number, inputs)
    elif option == "multiply":
        return multiply(number, inputs)
    elif option == "oct":
        return oct(number)
    elif option == "bksp":
        return bksp(number)
    elif option == "replace":
        return replace(number, inputs[0], inputs[1])
    elif option == "divide":
        return divide(number, inputs)

from queue import Queue

def get_All_possible_displayable_numbers(options, digits):
    
    l = Queue()
    l.put(0)

    numbers = {0}

    threshold = 10 ** digits

    while not l.empty():
        n = l.get()

        for (opt, inp) in options:
            a = operate(opt, n, inp)
            
            if a >= threshold:
                continue
            
            if (a in numbers):
                continue
            
            l.put(a)
            numbers.add(a)
            
    return numbers

options = [
    ("add", 5),
    ("multiply", 6),
    ("replace", (1,9)),
    ("oct", None),
    ("divide", 3),
    ("add", 3),
    ("multiply", 7),
    ("bksp", None),
    ("replace", (0,9))
]

optionsTest = [
    ("add", 9),
    ("multiply", 9),
    ("divide", 2),
    ("replace", (1,9)),
    ("oct", None),
    ("bksp", None),
]

print(sum(get_All_possible_displayable_numbers(options, 4)))
