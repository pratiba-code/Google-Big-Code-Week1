
# GOOGLE - THE BIG CODE
# WEEK 1: PROGRAMMING FUNDAMENTALS

# Day 3: Variables, Data Types and Input/Output

print("===== PROGRAMMING FUNDAMENTALS =====")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
marks = float(input("Enter your marks: "))

print("\nName:", name)
print("Age:", age)
print("Marks:", marks)

# Day 4: Conditional Statements

# Exercise 1: Positive, Negative or Zero
num = int(input("\nEnter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")

# Exercise 2: Odd or Even
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# Exercise 3: Largest of Three Numbers
a, b, c = 10, 25, 15

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)

# Exercise 4: Multiplication Table
print("\nMultiplication Table")
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# Exercise 5: Sum of Natural Numbers
n = int(input("\nEnter limit: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)

print("\nAll exercises completed!")
