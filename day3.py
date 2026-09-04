# Day 3 - Python Conditional Statements


# 1. if Statement

age = 25

print("1. IF Statement")

if age >= 18:
    print("You are eligible to vote.")

# OUTPUT:
# 1. IF Statement
# You are eligible to vote.


# 2. if-else Statement

age = 16

print("\n2. IF-ELSE Statement")

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

# OUTPUT:
# 2. IF-ELSE Statement
# You are not eligible to vote.


# 3. if-elif-else Statement

marks = 85

print("\n3. IF-ELIF-ELSE Statement")

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")

# OUTPUT:
# 3. IF-ELIF-ELSE Statement
# Grade: B


# 4. Nested if Statement

age = 22
has_id = True

print("\n4. Nested IF Statement")

if age >= 18:
    print("Age is valid.")

    if has_id:
        print("ID is available.")
        print("Entry allowed.")
    else:
        print("ID is not available.")
        print("Entry not allowed.")
else:
    print("Age is below 18.")

# OUTPUT:
# 4. Nested IF Statement
# Age is valid.
# ID is available.
# Entry allowed.


# 5. Positive, Negative or Zero

number = -5

print("\n5. Positive, Negative or Zero")

if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

# OUTPUT:
# 5. Positive, Negative or Zero
# The number is negative.


# 6. Even or Odd

number = 10

print("\n6. Even or Odd")

if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

# OUTPUT:
# 6. Even or Odd
# The number is even.