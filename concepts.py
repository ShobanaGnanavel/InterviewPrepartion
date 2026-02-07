#Decorator
def decorator(func):
    def wrapper(lst):
        filtered_lst = [i for i in lst if i<10]
        result = func(filtered_lst)
        return result
    return wrapper

@decorator
def count_lst(lst):
    count_dict={}
    for data in lst:
        if data in count_dict:
            count_dict[data]+=1
        else:
            count_dict[data]=1
    res=[key for key,val in count_dict.items() if val>1]
    for i in range(len(res)-1,0,-1):
        for j in range(i):
            if res[j]>res[j+1]:
                res[j],res[j+1]=res[j+1],res[j]

    return res

lst=[5,5,1,2,1,3,1,5,24,24,28,35]
print(count_lst(lst))

def refer(n):
    def decorator(fun):
        def wrapper(a,b):
            for i in range(n):
                print("a,b: {a},{b}")
                result = fun(a,b)
                print(f"result: {result}, count:{i}")
            return result
        return wrapper
    return decorator

@refer(3)
def add(a,b):
    return a+b

add(2,3)

# Generator
def number_generator():
    for i in range(1,6):
        yield i
    
gen= number_generator()

for num in gen:
    print(num)

#Iterator
lst=[1,2,3]
it=iter(lst)

print(next(it))
print(next(it))
print(next(it))
print(next(it))

#Custom Iterator
class CountDown:
    def __init__(self,start):
        self.current=start
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current<=0:
            raise StopIteration
        num = self.current
        self.current-=1
        return num
    
for val in CountDown(3):
    print(val)

# DuckTyping
class Cat:
    def sound(self):
        print('meow meow')
class Dog:
    def sound(self):
        print('whoa whoa')

def make_sound(animal):
    animal.sound()

c=Cat()
d=Dog()
make_sound(c)
make_sound(d)

# Python descriptors

# Descriptors are objects that define the behavior of attributes in other objects when they are accessed, set, or deleted.
# Descriptors are defined using at least one of the methods __get__, __set__, or __delete__.

class Descriptor:
    def __get__(self, instance, owner):
        return instance._value

    def __set__(self, instance, value):
        instance._value = value.upper()

class MyClass:
    attribute = Descriptor()

    def __init__(self, value):
        self._value = value

obj = MyClass('hello')
print(obj.attribute)  # hello
obj.attribute = 'world'
print(obj.attribute)  # WORLD

# super() function, 
#  The super() function returns a temporary object of the superclass, allowing you to call its methods.
# It's commonly used in the __init__ method to ensure that initializers of parent classes get called.

class Animal:
    def __init__(self, species):
        self.species = species

class Dog(Animal):
    def __init__(self, species, name):
        super().__init__(species)
        self.name = name

#  implement method overloading in Python
# Python doesn't support explicit method overloading like some other languages.
# However, we can achieve a similar effect using default arguments, variable-length argument lists, or keyword arguments.
class Greet:
    def hello(self, name=None):
        if name is not None:
            print(f"Hello, {name}")
        else:
            print("Hello, ")

# lambda functions in Python
# Lambda functions are small, anonymous functions defined using the lambda keyword. They can have multiple inputs but just one expression.
f = lambda x, y: x + y
print(f(1, 2))  # Output: 3


#  multi-level inheritance in Python
# Multi-level inheritance involves inheriting from a derived class, forming a chain of inheritance.
class Grandparent:
    pass

class Parent(Grandparent):
    pass

class Child(Parent):
    pass

# *args and **kwargs syntax in function signatures,

# *args and **kwargs are conventions used in Python to pass a variable number of non-keyword and keyword arguments, respectively, to a function.

# *args: Passes variable-length non-keyworded arguments list.
# **kwargs: Passes variable-length keyworded arguments dictionary.
def function_example(*args, **kwargs):
    for arg in args:
        print(arg)
    for key in kwargs:
        print(f"{key} = {kwargs[key]}")

function_example(1, 2, 3, a=4, b=5)

# implement a stack in Python

# You can use a list to implement a stack, utilizing the append() method for push operation and the pop() method for pop operation.

stack = []
stack.append(1)  # Push
stack.append(2)
print(stack.pop())  # Pop: 2
