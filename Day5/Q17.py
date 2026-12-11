def check(l: str) -> int:
    if l[0] == 'D':
        amt = int(l[2:])
    elif l[0] == 'W':
        amt = (-1) * int(l[2:])
    else:
        amt = 0
    return amt


lines = []
print('Enter Transaction log:')
while True:
    line = input('>')
    if line == '':
        break
    lines.append(line)

total = sum([check(line) for line in lines])
print(f'Bank account balance = {total}')