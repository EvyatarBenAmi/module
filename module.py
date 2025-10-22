# תרגיל 1

import math_utils
 
result_add = math_utils.add(2,4)

result_multiply = math_utils.multiply(2,4)


# תרגיל 2 

import random

numbers_random = []

for i in range(5):
    numbers_random.append(random.randint(1,100))
print(numbers_random)


# תרגיל 3

import math as m

num_squar = m.sqrt(16)


# תרגיל 4

import math

print(5 ** 2 * math.pi)


# תרגיל 5
import string_utils

print(string_utils.reverse_string("evyatar"))

print(string_utils.is_palindrome("momo"))
print(string_utils.is_palindrome("pullallup"))