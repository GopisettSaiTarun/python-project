# Day 2 - Python Operators


# Arithmetic Operators

a = 10
b = 3

print("Arithmetic Operators")

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)

# OUTPUT:
# Arithmetic Operators
# Addition: 13
# Subtraction: 7
# Multiplication: 30
# Division: 3.3333333333333335
# Floor Division: 3
# Modulus: 1
# Power: 1000


# Comparison Operators

print("\nComparison Operators")

print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

# OUTPUT:
# Comparison Operators
# a == b: False
# a != b: True
# a > b: True
# a < b: False
# a >= b: True
# a <= b: False


# Assignment Operators

x = 10

print("\nAssignment Operators")

print("Initial x:", x)

x += 5
print("After x += 5:", x)

x -= 3
print("After x -= 3:", x)

x *= 2
print("After x *= 2:", x)

x /= 4
print("After x /= 4:", x)

# OUTPUT:
# Assignment Operators
# Initial x: 10
# After x += 5: 15
# After x -= 3: 12
# After x *= 2: 24
# After x /= 4: 6.0


# Logical Operators

age = 23
has_id = True

print("\nLogical Operators")

print("age > 18 and has_id:", age > 18 and has_id)
print("age > 18 or has_id:", age > 18 or has_id)
print("not has_id:", not has_id)

# OUTPUT:
# Logical Operators
# age > 18 and has_id: True
# age > 18 or has_id: True
# not has_id: False