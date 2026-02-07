# Implementing a Stack in Python

# A stack follows LIFO (Last In, First Out).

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