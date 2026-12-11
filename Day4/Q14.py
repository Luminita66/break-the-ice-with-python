import re
text = input('>')

regex1 = re.compile('[a-z]')
regex2 = re.compile('[A-Z]')

lwr = len(re.findall(regex1,text))
upp = len(re.findall(regex2,text))
print(f'UPPERCASE {upp}\nLOWERCASE {lwr}')