# Question:
# Write a program which will find all such numbers which are divisible by 7 but are not a multiple of 5, between 2000 and 3200 (both included).The numbers obtained should be printed in a comma-separated sequence on a single line.
mylist = [x for x in range(2000,3200) if (x % 7 == 0) and (x % 5 != 0)]
print(mylist)

# Question:
# Write a program which can compute the factorial of a given number. Suppose the following input is supplied to the program: 8 Then, the output should be:40320

def factorial(n: int) -> int:
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return n * factorial(n-1)


num = 1
while True:
    try:
        num: int = int(input('Calculate the factorial of (integer): '))
        if num < 0:
            print('Factorial cannot be negative')
        else:
            print(f'{num}! = {factorial(num)}')
            break
    except ValueError:
        print('Please enter an integer!')

# Question:
# With a given integral number n, write a program to generate a dictionary that contains (i, i x i) such that is an integral number between 1 and n (both included). and then the program should print the dictionary.Suppose the following input is supplied to the program: 8
# Then, the output should be:
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64}

mydict : dict = {}
while True:
    try:
        num: int = int(input('Please enter an integer: '))
        if num < 0:
            print('Please enter an integer!')
        else:
            mydict = {i: i**2 for i in range(1, num+1)}
            print(f'For {num}, resulted dictionary is = {mydict}')
            break
    except ValueError:
        print('Please enter an integer!')

