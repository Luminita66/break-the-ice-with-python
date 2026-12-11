import re
text = input('>')
pattern = '(\\d+)'

res =re.findall(pattern,text)
print(res)