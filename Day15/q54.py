import re

email = "john@google.com elise@python.com"
print(email)
pattern = "(\\w+)@\\w+.com"
ans_name = re.findall(pattern,email)
print(ans_name)

pattern = "\\w+@(\\w+).com"
ans_comp = re.findall(pattern,email)
print(ans_comp)

pattern = "(\\w+)@(\\w+).com"
ans = re.findall(pattern,email)
print(ans)