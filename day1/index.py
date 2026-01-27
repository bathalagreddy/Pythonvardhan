# Variables => Containers which holds the data.
# Rules to create variables: 1. _ or letter 2. Can contain numbers, underscores, letters.

# Data types

# Integer => Whole numbers (without decimal point) [-Inf , +Inf] -3, 0, 1, 899 => Infinite 
# Float => -3.4, 1.0 => Infinite
# String => Anything written between double/single quotes is a string data type. "Aravind". "Maths" => Infinite
# Boolean => True/False (Yes/No) => 2

# name = input("Enter any integer:")
# Type casting => converting from one data type to another data type.
# "10" => int("10") => 10
# "10.5" => float("10.5") => 10.5
# print(type(name)) # <class 'str'>
# num = int(name)
# print(type(num)) # <class 'int'>


# num1 = "12.5"
# num1 = int(num1) # float("12.5") => 12.5
# print(type(num1)) # float


# Arithmatic operators
# +, -, *, /, %, **, //

# + => Addition / Concatenation
# - => Subtraction
# * => Asterisk Multiplication (3 * "abc" => "abcabcabc")
# / => Division => 11/2 => 5.5 Result of a division is always a floating point number.
# % => Modulus => reminder 11/2 => Quotient 5, Reminder 1
# ** => Exponentiation => 2**3 => 2^3=8
# // => Floor Division => 11//2 => 5

# result = "10" + "12"
# print(type(result) ) # "1012"

print(10 / 5) # 2.0
print(11 % 5) # reminder: 1
print(11 // 5) # 2.2 => int

print(2 * 4) # 8
print(2 * "abc") # "abc" + "abc" => "abcabc"

## Homework: Write a python program which takes an integer as an input and computes the sum of the digits in that number.

# Input: 1234
# Output: 1+2+3+4 => 10
