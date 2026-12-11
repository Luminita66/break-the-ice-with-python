from math import sqrt

lst = []
pos = {
    'X': 0,
    'Y': 0
}
while True:
    line = input('>')
    if line == '':
        break
    lst.append(line)

    print(lst)


    key  = str(line.split()[0]).upper()
    step = int(line.split()[1])

    if key == 'UP':
        pos['Y'] += step
    elif key == 'DOWN':
        pos['Y'] -= step
    elif key == 'LEFT':
        pos['X'] -= step
    elif key == 'RIGHT':
        pos['X'] += step

print(round(sqrt(pos['X']**2 + pos['Y']**2)))