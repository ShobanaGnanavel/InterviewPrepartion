#Generator
def read_in_chunks(fileobject,chunk_size=1024):
    while True:
        data = fileobject.read(chunk_size)
        if not data:
            break
        yield data
    
with open ('large_file.txt','r') as f:
    for chunk in read_in_chunks(f):
        print(f"Read {len(chunk)}:{chunk}")

#Decorator

from collections import Counter

def decorator(fun):
    def wrapper(lst):
        filtered_lst = [i for i in lst if i>10]
        res=fun(filtered_lst)
        return res
    return wrapper

@decorator
def test(lst):
    res=Counter(lst)
    out = [key for key,val in res.items() if val>1]
    return sorted(out)

lst=[5,15,1,12,1,3,12,15]
print(test(lst))