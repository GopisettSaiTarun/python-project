# Day 1 - Python Fundamentals
# Topics:
# Python basics, variables, data types,
# type conversion, input and output


# --------------------------------------------------
# 1. Variables and Data Types
# --------------------------------------------------

name = "Sai Tarun"          # String
age = 22                    # Integer
height = 5.8                # Float
is_student = True           # Boolean

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Student:", is_student)

print("\nData Types:")
print(type(name))
print(type(age))
print(type(height))
print(type(is_student))


# --------------------------------------------------
# 2. More Python Data Types
# --------------------------------------------------

numbers = [10, 20, 30]              # List
coordinates = (10, 20)              # Tuple
unique_numbers = {1, 2, 3}         # Set
student = {"name": "Sai", "age": 22}  # Dictionary

print("\nMore Data Types:")
print("List:", numbers)
print("Tuple:", coordinates)
print("Set:", unique_numbers)
print("Dictionary:", student)


# --------------------------------------------------
# 3. Type Conversion
# --------------------------------------------------

# String to Integer
age_string = "22"
age_number = int(age_string)

print("\nString to Integer:")
print(age_number)
print(type(age_number))


# Integer to Float
number = 10
decimal_number = float(number)

print("\nInteger to Float:")
print(decimal_number)
print(type(decimal_number))


# Integer to String
number = 100
number_string = str(number)

print("\nInteger to String:")
print(number_string)
print(type(number_string))


# Float to Integer
price = 99.99
price_integer = int(price)

print("\nFloat to Integer:")
print(price_integer)
print(type(price_integer))


# String to Float
marks_string = "85.5"
marks = float(marks_string)

print("\nString to Float:")
print(marks)
print(type(marks))


# Boolean to Integer
value = True
value_integer = int(value)

print("\nBoolean to Integer:")
print(value_integer)
print(type(value_integer))


# --------------------------------------------------
# 4. Input and Output
# --------------------------------------------------

user_name = input("\nEnter your name: ")
user_age = int(input("Enter your age: "))

print("Hello", user_name)
print("Your age is", user_age)


# --------------------------------------------------
# Expected Output
# --------------------------------------------------

"""
Name: Sai Tarun
Age: 22
Height: 5.8
Student: True

Data Types:
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>

More Data Types:
List: [10, 20, 30]
Tuple: (10, 20)
Set: {1, 2, 3}
Dictionary: {'name': 'Sai', 'age': 22}

String to Integer:
22
<class 'int'>

Integer to Float:
10.0
<class 'float'>

Integer to String:
100
<class 'str'>

Float to Integer:
99
<class 'int'>

String to Float:
85.5
<class 'float'>

Boolean to Integer:
1
<class 'int'>

Enter your name: Sai
Enter your age: 22
Hello Sai
Your age is 22
"""