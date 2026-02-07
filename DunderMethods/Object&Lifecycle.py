# Used when creating or representing an object.

# Method	Purpose	Example
# __init__(self, ...)	Initializes object attributes	obj = MyClass(10)
# __new__(cls, ...)	Controls object creation (rarely customized)	Used for singletons or immutables
# __del__(self)	Called before object is destroyed	For cleanup
# __repr__(self)	Developer-friendly string	repr(obj)
# __str__(self)	User-friendly string	print(obj)
# __format__(self, format_spec)	Custom formatting	f"{obj:.2f}"



# 2️⃣ When is __del__ called?

# When reference count of an object drops to zero.

# The garbage collector finds the object unreachable and removes it.

# Just before it’s deleted, Python automatically calls:


class Person:
    
    
    def __new__(cls, name,dept):
        print("Inside __new__")
        obj = super().__new__(cls) #gives access to the parent class (object by default) # allocate raw memory for a new Person object
        if name == "Shobana":
            print("Runtime customization: changing department")
            dept = "AI Team"
        obj.name = name
        obj.dept = dept
        return obj

    def __init__(self,name,dept):
        print("Inside __init__")
        # Here, attributes already exist from __new__
        print("From __new__:", self.name, "-", self.dept)
        # self.name=name
        # self.dept=dept

    def __repr__(self):
        return (f"Person('{self.name}','{self.dept}')")

    # def __str__(self):
    #     return f"Person:{self.name},{self.dept}"
    
    def __format__(self, format_spec):
        if format_spec == "Full":
            return f"Full: {self.name}_{self.dept}"

p=Person('Shobana','IT')
print(p)
print(format(p,'Full'))
print(f"{p:Full}")

import sys
import weakref
# weakref module to observe when an object is destroyed without increasing its reference count:
class FileHandler:
    def __init__(self, filename):
        self.file = open(filename, 'w')
        print("File opened.")

    def write_data(self, data):
        self.file.write(data)

    def __del__(self):
        print("File closed.")
        self.file.close()

fh = FileHandler("test.txt")
r = weakref.ref(fh)

print("Weakref exists:", r() is not None)
fh.write_data("Hello, Shobana!")
print("Ref count:", sys.getrefcount(fh))
del fh
print("Weakref after delete:", r())
#Here we are overriding the inbuilt methods. __new__ is called before__init__.
# if __str__ method is available then __repr__ needs to be called explicitly.
        
        
        
