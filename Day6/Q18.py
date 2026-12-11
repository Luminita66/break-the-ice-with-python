import re


regex = re.compile('(?=.*[0-9])(?=.*[a-z])(?=.*[A-Z])(?=.*[$#@]).{6,12}')
passwords = input('> ')
for password in passwords.split(','):
    if regex.match(password):
        print(f'Valid password: {password}')

print(f'********{passwords}****')

for password in passwords.split(','):
    dig, u_let, l_let, spec = False, False, False, False

    if  not (6 <= len(password) <= 12):
        break

    for c in password:
        if c.isdigit():
            dig = True
        elif c.isalpha() and c == c.upper():
            u_let = True
        elif c.isalpha() and c == c.lower():
            l_let = True
        elif c == '#' or c == '@' or c == '$':
            spec = True

        if dig and u_let and l_let and spec:
            print(f'Valid password: {password}')
            break

