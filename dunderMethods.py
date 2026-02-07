# __str__ is a special (dunder) method used to define how an object should be represented 
# as a string — mainly when printed using print() or converted using str().


# __repr__ is a special method that returns a string representation of an object that is
#  unambiguous and useful for developers or debugging.

# __format__ is a special (dunder) method that defines how an object should be formatted as 
# a string, especially when using:

# The built-in format() function

# Or f-strings (like f"{obj:some_format}")
# __format__ lets you customize how your object appears when it’s printed with formatting options.

class Employee:
    def __init__(self,name,role):
        self.name=name
        self.role=role
    
    def __str__(self):
        return f"Employee name: {self.name}, Role: {self.role}"
    
    def __repr__(self):
        return f"Employee('{self.name}', '{self.role}')"
    
    # def __format__(self, format_spec):
    #     if format_spec == "name":
    #         return f"{self.name}"
    #     elif format_spec == "salary":
    #         return f"{self.salary:.2f}"  # two decimal places
    #     elif format_spec == "full":
    #         return f"Employee({self.name}, Salary: ₹{self.salary:.2f})"
    #     return str(self)

emp=Employee('Shobana','PythonDeveloper')
print(emp)
print(repr(emp))
# print(f"{emp:name}")     # 👈 format by name
# print(f"{emp:salary}")   # 👈 format by salary
# print(f"{emp:full}")     # 👈 full custom output

# When is __str__ called?

# When you use print(object)

# When you use str(object)

# When the object is converted to string (e.g., in f-strings)


# from datetime import datetime

# now = datetime.now()

# print(str(now))   # calls __str__
# print(repr(now))  # calls __repr__

# ✅ Difference:

# __str__: neat, user-friendly (for displaying time)

# __repr__: detailed, developer-friendly (shows exact constructor call)

