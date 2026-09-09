# Day 4 - Python Loops

print("1. For Loop")

for i in range(1, 6):
    print("Number:", i)


print("\n2. For Loop with List")

fruits = ["Apple", "Banana", "Mango", "Orange"]

for fruit in fruits:
    print("Fruit:", fruit)


print("\n3. For Loop with String")

name = "Python"

for letter in name:
    print(letter)


print("\n4. While Loop")

count = 1

while count <= 5:
    print("Count:", count)
    count += 1


print("\n5. While Loop with Condition")

number = 10

while number >= 5:
    print("Number:", number)
    number -= 1


print("\n6. Break Statement")

for i in range(1, 10):
    if i == 6:
        break

    print("Number:", i)


print("\n7. Continue Statement")

for i in range(1, 6):
    if i == 3:
        continue

    print("Number:", i)


print("\n8. Nested Loop")

for i in range(1, 4):
    for j in range(1, 4):
        print("i =", i, "j =", j)