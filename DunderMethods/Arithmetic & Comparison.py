# Used for operator overloading.

# Operator	Method	Reverse	In-place
# +	__add__	__radd__	__iadd__
# -	__sub__	__rsub__	__isub__
# *	__mul__	__rmul__	__imul__
# /	__truediv__	__rtruediv__	__itruediv__
# //	__floordiv__	__rfloordiv__	__ifloordiv__
# %	__mod__	__rmod__	__imod__
# **	__pow__	__rpow__	__ipow__
# <, <=, >, >=, ==, !=	__lt__, __le__, __gt__, __ge__, __eq__, __ne__


class Vector:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        print(f'a:{self.a},b:{self.b}')
    
    # def __new__(cls,a,b):
    #     print("Inside __new__")
    #     obj=super().__new__(cls)
    #     obj.a=a+5
    #     obj.b=b+2
    #     return obj
        
    def __add__(self, other):
        if isinstance(other, Vector):                       #Checks whether other is an object of the Vector class
            return Vector(self.a + other.a, self.b + other.b)
        return NotImplemented


    def __mul__(self, scalar):
        if isinstance(scalar, (int, float)):
            return Vector(self.a * scalar, self.b * scalar)
        return NotImplemented

    def __sub__(a,b):
        if a>b:
            return a-b
        else: return a+b
    
   

v1 = Vector(2, 4)
v2 = Vector(5, 1)
print("v1:", vars(v1))
print("v2:", vars(v2))
print("v1 + v2 =", vars(v1 + v2))
print("v1 -v2=", vars(v1 * 3))

# print(10+15)
# Assumes a Vector class with attributes a and b
# Adds corresponding components:
# a values are added together
# b values are added together
# Returns a new Vector object (does not modify existing ones)
# Operator overloading methods should return an object of the same class, not raw data structures.

# v1 + v2
# It translates it internally to:
# python
# Copy code
# Vector.__add__(v1, v2)
# So:
# self → v1
# other → v2
# That’s it. No magic — just method calling.