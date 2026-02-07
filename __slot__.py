# ✅ 1. __dict__ in Python
# 🔹 What it is

# __dict__ is a dictionary that stores all instance attributes of an object.

# 🔹 How it works

# When you assign attributes to an object, Python stores them as key-value pairs inside __dict__.

# 🔹 Example
class Person:
    pass

p = Person()
p.name = "Shobana"
p.age = 25

print(p.__dict__)

# ✔ Output
# {'name': 'Shobana', 'age': 25}

# 🔹 Characteristics

# Dynamic (can add/remove attributes anytime)

# Flexible

# Uses more memory

# Slightly slower attribute access

# ✅ 2. __slots__ in Python
# 🔹 What it is

# __slots__ is a class-level declaration that restricts which attributes an object can have.

# 🔹 How it works

# Python creates a fixed memory layout for listed attributes and removes __dict__.

# 🔹 Example
class Person:
    __slots__ = ('name', 'age')

p = Person()
p.name = "Shobana"
p.age = 25


# Trying to add nesw attribute:

p.city = "Chennai"  # ❌ AttributeError

# 🔥 Key Differences (Side-by-Side)
# Feature	__dict__	__slots__
# Storage type	Dictionary	Fixed slots (array-like)
# Memory usage	Higher	Lower
# Attribute creation	Dynamic	Restricted
# Speed	Slightly slower	Faster
# Can add new attributes	Yes	No
# Exists by default	Yes	No
# Good for	Flexible objects	Many objects / performance
# ⚠ Important Notes (Interview Points)
# 🔹 Slots remove __dict__
# getattr(p, "__dict__", None)  # None

# 🔹 You can have both
class Person:
    __slots__ = ('name', 'age', '__dict__')


# Now:

# name, age → stored in slots

# Other attributes → stored in __dict__

# 🧠 One-Line Interview Answer

# __dict__ stores object attributes dynamically in a dictionary, while __slots__ restricts attributes to a fixed set, reducing memory usage and improving performance.

# 🎯 When to use which?
# Use __dict__ when:

# You need flexibility

# Objects have changing attributes

# Use __slots__ when:

# Creating thousands/millions of objects

# Memory and performance matter

# Attribute set is fixed