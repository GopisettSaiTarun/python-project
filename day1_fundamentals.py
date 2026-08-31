# ==========================================
# Python Day 1 - Fundamentals
# ==========================================

# 1. What is Python?
print("Welcome to Python Day 1!")
print("Python is a high-level, interpreted programming language.")
print("Python is popular because it is simple, readable, and versatile.")

# ------------------------------------------
# 2. Variables
# ------------------------------------------

name = "Sai Tarun"
age = 23
salary = 25000.50
is_working = True

print("\n--- Variables ---")
print("Name:", name)
print("Age:", age)
print("Salary:", salary)
print("Working:", is_working)

# ------------------------------------------
# 3. Data Types
# ------------------------------------------

integer_value = 100
float_value = 99.99
string_value = "Python"
boolean_value = True

print("\n--- Data Types ---")
print(integer_value)
print(type(integer_value))

print(float_value)
print(type(float_value))

print(string_value)
print(type(string_value))

print(boolean_value)
print(type(boolean_value))

# ------------------------------------------
# 4. Type Conversion
# ------------------------------------------

number_string = "100"

number_int = int(number_string)
number_float = float(number_string)
number_string_again = str(number_int)

print("\n--- Type Conversion ---")
print("Original:", number_string, type(number_string))
print("Integer:", number_int, type(number_int))
print("Float:", number_float, type(number_float))
print("String:", number_string_again, type(number_string_again))

# ------------------------------------------
# 5. Input and Output
# ------------------------------------------

print("\n--- User Input ---")

user_name = input("Enter your name: ")
user_age = input("Enter your age: ")

print("Hello", user_name)
print("Your age is", user_age)

# input() always returns a string.
# Convert the age into an integer.

user_age = int(user_age)

print("Next year your age will be:", user_age + 1)

# ------------------------------------------
# 6. Simple Calculation
# ------------------------------------------

first_number = int(input("\nEnter first number: "))
second_number = int(input("Enter second number: "))

total = first_number + second_number

print("First number:", first_number)
print("Second number:", second_number)
print("Total:", total)

# ------------------------------------------
# Day 1 Completed
# ------------------------------------------

print("\nDay 1 Python Fundamentals Completed!")