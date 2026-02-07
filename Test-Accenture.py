# ip = ["karthik","kavya","aparna","ramya","logesh"]
# out = filter(lambda word:word[0]=='k',ip)
# print(list(out))

inp=["a","b","c","a","h","h","c","i","j","k"]
# out=["a","b","c","h","i","j","k"]

res=list(dict.fromkeys(inp))
# res = []
# for ch in inp:
#     if ch not in res:
#         res.append(ch)

print(res)
# def count_var(inp):
#     dic={}
#     lst = list(inp)
#     for ch in lst:
#         dic[ch]=dic.get(ch,0)+1
#     return dic
        

# inp='aaabbbcddeefffff'
# print(count_var(inp))


# class Example:
#     class_var=123
    
#     def __init__(self,name):
#         self.name = name