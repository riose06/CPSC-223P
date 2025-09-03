# Name: Ethan Rios
# CWID: 880071006
# Email: eirios@csu.fullerton.edu

#FUNCTION #1
# Quadratic fuction can't process complex numbers (such as sqrt of negatives)
# Would need to import math library for situations such as that
def quadratic(a, b, c,):
    sol1 = (-b + ((b ** 2) - (4 * a * c)) ** .5) / (2 * a)
    sol2 = (-b - ((b ** 2) - (4 * a * c)) ** .5) / (2 * a)

    return sol1, sol2

# EXAMPLE #1
print(quadratic(1, -5, 6))

# FUNCTION #2
# Pythagorean theorom
def pythagorean_theorom(a, b):
    hypotenuse = ((a ** 2) + (b ** 2)) ** .5

    return hypotenuse

# EXAMPLE #2
print(pythagorean_theorom(8, 15))

# FUNCTION #3
# List creation
def list_creation(name, food, drink):
    list = [name, food, drink]
    return list

# EXAMPLE #3
print(list_creation("Ethan", "Tacos", "Water"))

# FUNCTION #4
# Reverse name
def reverse_name(name):
    reverse = name[::-1]
    
    return reverse

# EXAMPLE #4
print(reverse_name("ETHAN"))

# FUNCTION #5
# Swap elements in a list
def swap_element(list, index1, index2):
    temp = list[index1]
    list[index1] = list[index2]
    list[index2] = temp

    return list

# EXAMPLE #5
print(swap_element(["dog", "cat", "bird", "lion", "gorilla"], 0, 4))