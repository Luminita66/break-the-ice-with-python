import re

regex1 = re.compile('[a-zA-Z]')
regex2 = re.compile('[0-9]')

text = input('Your text: ')

match_letters = regex1.findall(text)
match_digits = regex2.findall(text)
print(f'LETTERS: {len(match_letters)}')
print(f'DIGITS: {len(match_digits)}')

#text = input('Your text: ')

letters = len([l in text.lower() for l in text if l.isalpha()])
digits = len([d in text for d in text if d.isdigit()])
print(f'LETTERS: {letters}')
print(f'DIGITS: {digits}')