line = None
input_lines =[]
while True:
     line = input('Enter lines of test: ')
     if line == '':
         break
     input_lines.append(line.upper())

print('\n'.join(input_lines))


#using generators
def user_input() -> str:
    while True:
        txt = input('Enter line of test: ')
        if txt == '':
            return txt
        yield txt.upper()

print('\n'.join(user_input()))