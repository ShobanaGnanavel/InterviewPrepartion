# @property is a built-in decorator used to define getters, setters, and deleters in a 
# Pythonic way — without explicitly calling methods like get_value() or set_value().

class Employee:
    def __init__(self,salary):
        self.__salary=salary
    
    def get_salary(self):
        return self.__salary
    
    def set_salary(self,value):
        if value<0:
            raise ValueError('Salary cannot be negative')
        self.__salary=value

class Employee_with_property:
    def __init__(self,salary):
        self.__salary=salary
    
    @property
    def salary(self):
        return self.__salary
    
    @property.setter
    def salary(self,value):
        if value<0:
            raise ValueError('Salary cannot be negative')
        self.__salary=value


emp = Employee(5000)
emp.set_salary(7000)
print(emp.get_salary())
emp1 = Employee_with_property(5000)
emp1.salary = 7000        # uses setter
print(emp1.salary)        # uses getter


class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero!")
        self._celsius = value

    @celsius.deleter
    def celsius(self):
        print("Deleting temperature...")
        del self._celsius

t = Temperature(25)
print(t.celsius)     # getter
t.celsius = 100      # setter
del t.celsius        # deleter

# A property object looks like:

# property(
#     fget=<getter>,
#     fset=<setter>,
#     fdel=<deleter>,
# )

# The decorator chain works like this:

# 1️⃣ @property creates the property with fget=celsius
# 2️⃣ @celsius.setter replaces the setter inside that same property
# 3️⃣ @celsius.deleter adds the deleter inside that same property

# If all three had different names, Python would have no way to know they belong together.
