# Day 5 - Python Functions

# Topics:
# Creating functions, calling functions, parameters,
# return values, default parameters, keyword arguments


# --------------------------------------------------
# 1. Creating and Calling a Function
# --------------------------------------------------

print("1. Creating and Calling a Function")


def greet():
    print("Hello, welcome to Python!")


greet()


# Output
"""
1. Creating and Calling a Function
Hello, welcome to Python!
"""


# --------------------------------------------------
# 2. Function with a Parameter
# --------------------------------------------------

print("\n2. Function with a Parameter")


def greet_user(name):
    print("Hello", name)


greet_user("Tarun")


# Output
"""
2. Function with a Parameter
Hello Tarun
"""


# --------------------------------------------------
# 3. Function with Multiple Parameters
# --------------------------------------------------

print("\n3. Function with Multiple Parameters")


def add_numbers(a, b):
    print("Sum:", a + b)


add_numbers(10, 20)


# Output
"""
3. Function with Multiple Parameters
Sum: 30
"""


# --------------------------------------------------
# 4. Function with Return Value
# --------------------------------------------------

print("\n4. Function with Return Value")


def multiply_numbers(a, b):
    return a * b


result = multiply_numbers(5, 4)

print("Multiplication:", result)


# Output
"""
4. Function with Return Value
Multiplication: 20
"""


# --------------------------------------------------
# 5. Function with Default Parameter
# --------------------------------------------------

print("\n5. Function with Default Parameter")


def welcome(name="User"):
    print("Welcome", name)


welcome()
welcome("Tarun")


# Output
"""
5. Function with Default Parameter
Welcome User
Welcome Tarun
"""


# --------------------------------------------------
# 6. Function with Multiple Parameters
# --------------------------------------------------

print("\n6. Function with Multiple Parameters")


def student_details(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)


student_details("Tarun", 23, "Python")


# Output
"""
6. Function with Multiple Parameters
Name: Tarun
Age: 23
Course: Python
"""


# --------------------------------------------------
# 7. Keyword Arguments
# --------------------------------------------------

print("\n7. Keyword Arguments")


def employee_details(name, department):
    print("Name:", name)
    print("Department:", department)


employee_details(
    name="Tarun",
    department="IT"
)


# Output
"""
7. Keyword Arguments
Name: Tarun
Department: IT
"""


# --------------------------------------------------
# 8. Practical Example
# --------------------------------------------------

print("\n8. Practical Example")


def calculate_total(price, quantity):
    return price * quantity


price = 100
quantity = 3

total = calculate_total(price, quantity)

print("Price:", price)
print("Quantity:", quantity)
print("Total:", total)


# Output
"""
8. Practical Example
Price: 100
Quantity: 3
Price: 100
Quantity: 3
Total: 300
"""