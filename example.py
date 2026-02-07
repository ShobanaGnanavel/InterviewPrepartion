# class Solution:
#     def getLastDigit(self, a, b):
#         # code here 
#         temp=a%10
#         res=a//10
#         return res%10

# s=Solution()
# print(s.getLastDigit(35,10))

# import numpy as np 
# # arr=np.array([1, 3, 2, 4, 5]) 
# arr=np.array([[1,2,3],[0,5,2],[2,3,4]])
# # print(arr.argsort( ) [ -N: ][: : -1]) 
# print(arr[arr[:-1].argsort()]) 

# dunderMethods.py

# def some_function(string1,string2):
    
#     print(eval(string1+string2))

# def divide(a, b):
#     return a / b
# some_function('Shobana','Arun')

# sort a dictionary by its values
# d = {'apple': 15, 'banana': 10, 'cherry': 20}
# filtered_dict = dict(filter(lambda item:item[1]>10,d.items()))
# sorted_d = dict(sorted(filtered_dict.items(), key=lambda item: item[1],reverse=True))
# print(sorted_d)

# # implement a singleton pattern in Python
# class Singleton:
#     _instance = None
    
#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance = super().__new__(cls)
#         return cls._instance

# # else clause in a loop
# for i in range(5):
#     print(i)
# else:
#     print("Loop finished")

# # map function work in Python
# numbers = [1, 2, 3, 4]
# squared = map(lambda x: x**2, numbers)
# print(list(squared))  # Output: [1, 4, 9, 16]

# dynamically create a new class at runtime
# type(class_name, bases, attributes_dict)
MyClass = type('MyClass', (object,), {'x': 10})
obj = MyClass()
print(obj.x)  # Output: 10
# 'MyClass' → name of the class being created
# (object,) → tuple of base classes (here it inherits from object)
# {'x': 10} → dictionary of attributes for the class

# zip function
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
result = zip(names, ages)
print(list(result))  # Output: [('Alice', 25), ('Bob', 30), ('Charlie', 35)]


# merge two dictionaries
d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'c': 4}
merged = {**d1, **d2}
print(merged)  # Output: {'a': 1, 'b': 3, 'c': 4}

# @property decorator do in Python
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def diameter(self):
        return self._radius * 2

circle = Circle(5)
print(circle.diameter)  # Output: 10

#  __slots__ attribute in a Python
# When using __slots__, Python replaces the instance dictionary with fixed memory slots for the listed attributes, 
# making attribute access faster and reducing memory usage.
# Python sees __slots__ during class creation
# When the class Person is created, Python notices:
# __slots__ = ('name', 'age')
# This tells Python:
# “Create space only for two attributes: name and age”
# “Do NOT create a __dict__ for this object”
# So normally, an object looks like this:
# object
#  └── __dict__  (stores attributes as a dictionary)
# But here, Python creates:
# object
#  ├── slot for 'name'
#  └── slot for 'age'

# These are stored in an internal structure like a C-array, not a dictionary.
class MyClass:
    __slots__ = ['x', 'y']

    def __init__(self, x, y):
        self.x = x
        self.y = y


class Person:
    def __init__(self):
        self.name = "Shobana"
        self.age = 25

p = Person()

print(p.__dict__)       #Every normal Python object stores its attributes in a dictionary called __dict__.
# __slots__, Python removes the instance dictionary, unless you explicitly add "__dict__".
class Person:
    __slots__ = ('name', 'age')

p = Person()
p.name = "Shobana"
p.age = 25

# Check slots
print("Slots:", Person.__slots__)

# Try to print __dict__
print("Dict:", getattr(p, "__dict__", None))

# Without __slots__

# Python stores:
# p.__dict__ = {
#     "name": "Shobana",
#     "age": 25
# }

# With __slots__

# Python stores:
# p.<slot index 0> = "Shobana"
# p.<slot index 1> = 25
# No dictionary.


# Remove duplicates (preserve order)
lst=[1, 3, 2, 4, 5,2,3,5,3]
print(list(dict.fromkeys(lst)))
# Hash table → ensures uniqueness.
# Insertion order in dict (3.7+) → ensures order is preserved.
# This makes list(dict.fromkeys(lst)) a simple, fast, order-preserving way to remove duplicates from a list.