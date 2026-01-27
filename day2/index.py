# print(1.0 >= True) # 1 > 1

"""
Comparison operators (Binary Operators): 
1. Can be operated between any two same data types.
2. All numeric data types can also use these operators. (int, float, boolean)
3. The result a comparison statement is always a boolean.

False => 0 / 0.0
True => 1 / 1.0
"""

"""
Logical operators (Binary operators): or, and
not -> Unary operator 

1. The result of logical statement can be of any data type.

true => 1, false => 0

or operator: A or B => if any single operand is a true value then the result will be true.
If first operand is a True/Truthy value then the result will be whatever the first operand irrespective of the second operand's value.
If the first operand is a False/Falsy value then the result will be whatever the second operand is.

A       B           Result (A or B)
True    True        True
True    False       True
False   True        True
False   False       False

and operator: If at least one operand is false then the result will be false.
A       B           Result
True    True        True
True    False       False
False   True        False
False   False       False

not operator: not A
A       result
True    False
False   True

Truthy and Falsy values: 

Falsy: False, 0, 0.0, "", None
Truth: All remaining values are truthy values for example:  1.3, "a", " "

1. Logical operators can be operated between any two data types. If the operands are not boolean data types then python treat them as either a flasy or a truthy value before operating.
2. If the first operand is a False/Falsy value then the result would be first operand itself irrespective the second operand's value.
3. If the first operand is a True/Truthy value then the result woild be second operand.
"""

# print(True or False) # True
# print(0 or 90.378) # "abc"
# # print(True or "amjdkjdk") # True

# print("abc" or 0) # "abc" is a truthy value so the result will be "abc" irrespective of the second operand's value.

# print(None and 39839) # ""

# print(not True) # False
# print(not "")

# print("ab" or "ab") # ab


"""
Conditional statements: 
if, elif => We need to provide a boolean expression or a value.
else

if expression/value:
    Line1
    Line2
    Lin3

if condition:
    Block1
else:
    Block2

- else statement should always come right after the if,elif statement.
- In an if,elif, elif...., else ladder always a single block gets executed.

if condition1:
    Block1
elif condition2:
    Block2
elif condition3:
    Block3
else:
    Block4

"""

# if 10%2 == 0: # 0 == 0 => True
#     print("First line")
#     print("Second line")

# Take a number as input and print if it's even or odd.
# num = int(input("Enter a number"))
# if num % 2 == 0:
#     print("Even")
# if num%2 != 0:
#     print("Odd")

# num = int(input("Enter a number"))
# if num % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

# Take the marks as an input and decide on the grade. 0 - 100
# A -> 90 - 100
# B -> 80 - 90
# C -> 35 - 80
# F -> below 35

# score = float(input("Enter your marks")) # 45.6, 90, 96.6, 99.9
# # score input will always ne [0, 100]
# if score >= 90: 
#     print("A")
# elif 80 <= score < 90: # 80 <= score and score < 90 => score [80, 90)
#     print("B")
# elif 35 <= score < 80: # 35 <= score and score < 80
#     print("C")
# else:
#     print("F")

# Homework: Print "invalid score" if the score if not in the bounds of [0, 100]

# Ternary operator is a shorthand for if,else statement
# Value1 if condition else Value2
# num = int(input("Enter a number"))
# message = "Even" if num % 2 == 0 else "Odd"
# print(message)

# num = 564
# # sum of digits : 4 + 5 = 9
# sum = 0 # initially sum has to be zero befor we add anything to it.

# # 45 % 10 => 5, 4 % 10 -> 4
# # 45 % 10 -> 5 , 45 // 10 = 4, 

# sum = sum + num % 10 # sum = 0 + 45 % 10 = 5
# # After 145th line: sum = 5
# num = num // 10 # 45 // 10 => 4
# # num = 4, sum = 5
# sum = sum + num % 10 # sum = 5 + 4 % 10 => 9
# print(sum)

# Loop -> Execute a piece of code for n times where n can be anything between 0 and infinite.
# for , while 

# range(start, stop, step) function
# I want to run a block of code for 4 times: range(0, 4, 1) => [0,1,2,3 ]

# for variable in range():
#   Code block

# for num in range(0, 4, 1):
#     print(num)

# Find the sum of first n even numbers . 
# First 3 even numbers: 0, 2, 4 => 2*(1-1), 2*(2 - 2), 2*(3 - 1)
# First 4 even numbers: 0, 2, 4, 6
# What is nth even number: 2 (n - 1)

# 0, 2, 4, 6, 8, 10, 12, 14, ....
# 2(1 - 1), 2(2-1), 2(3-1), 2(4-1)
# 2(n-1) => 2n - 2 + 1 => 2n - 1
# n = int(input("Enter a number"))
# for num in range(0, 2*n - 1, 2): # range(0, 13, 2): [0, 2, 4, 6, 8, 10, 12]
#     print(num)


# While codition:
#   Block

num = int(input("Enter a number"))
# num = 2
# while num < 3: # 3 < 3
#     print(num) # 2
#     num = num + 1 # num = 3
# print("Ended while loop")

# checks the condition => True => Block => Checks the condition => True => Block
# break => Can be used to terminate the loop instantly.
# continue => skips the current iteration and goes for the next

while num > 0:  # num = 2 > 0 => True
    print("First statement")
    continue
    print("Second statement")
print("Right after the loop")