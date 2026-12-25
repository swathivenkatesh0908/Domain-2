# Day 4 - Conditional Statements and Loops

# Exercise 1: Even or Odd

print("Exercise 1: Even or Odd")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Exercise 2: Largest of Three Numbers

print("\nExercise 2: Largest Number")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Exercise 3: Pass or Fail

print("\nExercise 3: Pass or Fail")

mark = int(input("Enter mark out of 100: "))

if mark < 0 or mark > 100:
    print("Invalid mark")
elif mark >= 50:
    print("Pass")
else:
    print("Fail")


# Exercise 4: Print Numbers from 1 to 10

print("\nExercise 4: Numbers from 1 to 10")

for i in range(1, 11):
    print(i)


# Exercise 5: Sum of First 10 Natural Numbers

print("\nExercise 5: Sum of Natural Numbers")

total = 0

for i in range(1, 11):
    total = total + i

print("Total:", total)