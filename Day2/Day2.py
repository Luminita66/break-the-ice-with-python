# Question:
# Write a program which accepts a sequence of comma-separated numbers from console and generate a list and a tuple which contains every number.Suppose the following input is supplied to the program:
#
# 34,67,55,33,12,98
# Then, the output should be:
#
# ['34', '67', '55', '33', '12', '98']
# ('34', '67', '55', '33', '12', '98')
*import numpy
from unicodedata import digit

import re

pattern: re.Pattern[str]   = re.compile('[0-9,]+')

while True:
    s = input('Please enter list of integers separated by comma: ')
    match = re.fullmatch(pattern, s, flags=0)

    print(match)

    if match is None:
        print('Invalid entry!')
    else:
        break

lst: list = s.split(',')
tpl: tuple = tuple(n for n in lst)
print(lst)
print(tpl)

#################
# Question:
# Define a class which has at least two methods:
#
# getString: to get a string from console input
# printString: to print the string in upper case.
# Also please include simple test function to test the class methods.
class Question5():
    s: str
    def __init_(self):
        self.s = ''
    def get_string(self):
        self.s = input('Please enter your string: ')

    def print_string(self):
        print(self.s.upper())

obj = Question5()
obj.get_string()
obj.print_string()
print(obj.s)

# Question:
# Write a program that calculates and prints the value according to the given formula:
#
# Q = Square root of [(2 * C * D)/H]
#
# Following are the fixed values of C and H:
#
# C is 50. H is 30.
#
# D is the variable whose values should be input to your program in a comma-separated sequence.For example Let us assume the following comma separated input sequence is given to the program:
#
# 100,150,180
# The output of the program should be:
#
# 18,22,24

def question6(d: int) -> int:
    c = 50
    h = 30
    return ((2 * c * d) / h)**(1/2)

s = input('Please enter a comma-separated sequence of numbers: ')
results: list[int] = [round(question6(int(n))) for n in s.split(',')]
print(','.join(map(str, results)))

####################
# Question:
# _Write a program which takes 2 digits, X,Y as input and generates a 2-dimensional array. The element value in the i-th row and j-th column of the array should be i _ j.*
#
# Note: i=0,1.., X-1; j=0,1,¡­Y-1. Suppose the following inputs are given to the program: 3,5
#
# Then, the output of the program should be:
#
# [[0, 0, 0, 0, 0], [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]]

import numpy as np

x: int = 3
y:  int = 5
#row: np.array = np.array(x)
arr: np.array = np.array(x,y)

for i in range(0, x-1):
    for j in range(0, y-1):
        elem = i * j
        arr[i,j].append(elem)
print(arr)
