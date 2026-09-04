# Day 4 - Python Loops


# 1. For Loop

print("1. FOR LOOP")

for i in range(1, 6):
    print("Number:", i)


# 2. For Loop with List

print("\n2. FOR LOOP WITH LIST")

fruits = ["Apple", "Banana", "Mango", "Orange"]

for fruit in fruits:
    print("Fruit:", fruit)


# 3. For Loop with String

print("\n3. FOR LOOP WITH STRING")

name = "Python"

for letter in name:
    print(letter)


# 4. While Loop

print("\n4. WHILE LOOP")

count = 1

while count <= 5:
    print("Count:", count)
    count += 1


# 5. While Loop with Condition

print("\n5. WHILE LOOP WITH CONDITION")

number = 10

while number >= 5:
    print("Number:", number)
    number -= 1


# 6. Break Statement

print("\n6. BREAK STATEMENT")

for i in range(1, 10):
    if i == 6:
        break

    print("Number:", i)


# 7. Continue Statement

print("\n7. CONTINUE STATEMENT")

for i in range(1, 6):
    if i == 3:
        continue

    print("Number:", i)


# 8. Nested Loop

print("\n8. NESTED LOOP")

for i in range(1, 4):
    for j in range(1, 4):
        print("i =", i, "j =", j)