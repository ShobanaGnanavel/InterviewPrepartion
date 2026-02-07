#move zeores to end
def move_zeroes(lst):
    non_zero=0
    for i in range(len(lst)):
        if lst[i]!=0:
            lst[i],lst[non_zero]=lst[non_zero],lst[i]
            non_zero+=1
    return lst

# print(move_zeroes([0,1,0,0,2,0,3,0]))

import numpy as np
lst=[1,12,34,2,4,5,19,17]
arr=np.array(lst)
out=np.where((arr>10) & (arr<20),0,arr)
print(out)

def int_to_binary(n):
    binary=""
    while n>0:
        rem = n%2
        binary=str(rem)+binary
        n //=2
    return binary


print(int_to_binary(10))

def int_to_binary(n):
    if n == 0:
        return ""
    return int_to_binary(n // 2) + str(n % 2)

n = 10
print(int_to_binary(n) if n != 0 else "0")

n = 10
binary = f"{n:b}"
print(binary)

n = 10
binary = format(n, 'b')
print(binary)

def binary_to_int(binary):
    decimal = 0
    for bit in binary:
        decimal = decimal * 2 + int(bit)
    return decimal

print(binary_to_int("1010"))

def binary_to_int(binary):
    if not binary:
        return 0
    return int(binary[0]) * (2 ** (len(binary) - 1)) + binary_to_int(binary[1:])

print(binary_to_int("1010"))

class Test:
    def hello(self):
        print('Hello')

    @classmethod
    def hi(cls):
        print("hi")
    
    @staticmethod
    def wel():
        print('Welcome')

t = Test()
t.hello()
t.hi()
t.wel()
Test.hello(t) #since we are calling the instance method using class name we have to explicitly pass object
Test.hi()
Test.wel() 
