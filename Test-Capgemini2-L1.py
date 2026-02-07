def search(lst,val):
    l,r = 0,len(lst)
    while(l<r):
        mid = (l+r)//2
        if lst[mid] ==val:
            return val
        elif lst[mid]>val:
            l=mid+1
        else:
            u=mid-1
        

import threading

def print_number():
    for i in range(10):
        print(i)

def print_words():
    for w in "ABCDEF":
        print(w)

t1= threading.Thread(target=print_number)
t2= threading.Thread(target=print_words)

t1.start()
t2.start()

t1.join()
t2.join()


# def stack(lst):
#     stack = []
#     i=0
#     while i<len(lst):
#         stack.append(lst.pop())
#         i+=1

class Stack:
    def __init__(self):
        self.stack=[]
    
    def push(self,item):
        self.stack.append(item)
    
    def pop(self):
        if self.stack:
            return self.stack.pop()
        return "stack is empty"
    
    def peek(self):
        if self.stack:
            return self.stack[-1]
        return "stack is empty"
    

s = Stack()
s.push(10)
s.push(20)
print(s.pop())   # 20
print(s.peek())  # 10

filter(lambda x:x%2==0,lst)