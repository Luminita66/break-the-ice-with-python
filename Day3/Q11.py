
def binarystring_to_decimal(s: str) -> int:
    x = 0
    pwr = len(s)
    for i in range(len(s)-1):
        pwr -= 1
        x += int(s[i]) * pow(2, pwr)
    return x

def divide_by_5(s:str) -> bool:
    n = binarystring_to_decimal(s)
    return n % 5 == 0

text = input('Enter a sequence of comma separated 4 digit binary numbers: ')
words = text.split(',')

#v1: with my funct to convert binary to decimal
for w in words:
    dec1 = binarystring_to_decimal(w)
    if dec1 % 5 == 0:
        print(w)

#v2: with build in bin to int function
for w in words:
    dec2 = int(w, 2) # converts to a base 2 integer
    if dec2 % 5 == 0:
        print(w)
        
# v3: with filter function and my func
results = list(filter(divide_by_5, words))
print(' '.join(results))