# Day 4 - Python Loops

# Topics:
# For loop, while loop, break, continue,
# nested loops, loops with lists and strings


# --------------------------------------------------
# 1. For Loop
# --------------------------------------------------

print("1. For Loop")

for i in range(1, 6):
    print("Number:", i)


# Output
"""
1. For Loop
Number: 1
Number: 2
Number: 3
Number: 4
Number: 5
"""


# --------------------------------------------------
# 2. For Loop with List
# --------------------------------------------------

print("\n2. For Loop with List")

fruits = ["Apple", "Banana", "Mango", "Orange"]

for fruit in fruits:
    print("Fruit:", fruit)


# Output
"""
2. For Loop with List
Fruit: Apple
Fruit: Banana
Fruit: Mango
Fruit: Orange
"""


# --------------------------------------------------
# 3. For Loop with String
# --------------------------------------------------

print("\n3. For Loop with String")

name = "Python"

for letter in name:
    print(letter)


# Output
"""
3. For Loop with String
P
y
t
h
o
n
"""


# --------------------------------------------------
# 4. While Loop
# --------------------------------------------------

print("\n4. While Loop")

count = 1

while count <= 5:
    print("Count:", count)
    count += 1


# Output
"""
4. While Loop
Count: 1
Count: 2
Count: 3
Count: 4
Count: 5
"""


# --------------------------------------------------
# 5. While Loop with Condition
# --------------------------------------------------

print("\n5. While Loop with Condition")

number = 10

while number >= 5:
    print("Number:", number)
    number -= 1


# Output
"""
5. While Loop with Condition
Number: 10
Number: 9
Number: 8
Number: 7
Number: 6
Number: 5
"""


# --------------------------------------------------
# 6. Break Statement
# --------------------------------------------------

print("\n6. Break Statement")

for i in range(1, 10):
    if i == 6:
        break

    print("Number:", i)


# Output
"""
6. Break Statement
Number: 1
Number: 2
Number: 3
Number: 4
Number: 5
"""


# --------------------------------------------------
# 7. Continue Statement
# --------------------------------------------------

print("\n7. Continue Statement")

for i in range(1, 6):
    if i == 3:
        continue

    print("Number:", i)


# Output
"""
7. Continue Statement
Number: 1
Number: 2
Number: 4
Number: 5
"""


# --------------------------------------------------
# 8. Nested Loop
# --------------------------------------------------

print("\n8. Nested Loop")

for i in range(1, 4):
    for j in range(1, 4):
        print("i =", i, "j =", j)


# Output
"""
8. Nested Loop
i = 1 j = 1
i = 1 j = 2
i = 1 j = 3
i = 2 j = 1
i = 2 j = 2
i = 2 j = 3
i = 3 j = 1
i = 3 j = 2
i = 3 j = 3
"""