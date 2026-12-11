from operator import itemgetter

def gen_dict_item_to_str(d: dict):
    for k, v in d.items():
        yield f'{k}: {v}'

words = input('>').split(' ')
# print(words)
words.sort(key=itemgetter(0))
# print(words)
result = dict.fromkeys(words, 0)
# print(result)

for i in range(len(words)):
    result[words[i]] += 1

print('\n'.join(gen_dict_item_to_str(result)))

# for k in result.keys():
#     print(f'{k}: {result[k]}')



from pprint import pprint
p=input().split()
pprint({i:p.count(i) for i in p})