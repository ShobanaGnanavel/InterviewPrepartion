# What is a Dataclass in Python?

# Answer (Interview-ready):

# A dataclass is a Python feature (introduced in Python 3.7) that automatically generates special methods like __init__, __repr__, __eq__, and others for classes that primarily store data.
# It reduces boilerplate code and makes data-holding classes cleaner and more readable.

# 🔹 Why Dataclass is Needed?

# Without dataclass

class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age


# With dataclass

from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int


# ✔ Less code
# ✔ More readable
# ✔ Type hints included
# ✔ Auto-generated methods

# 🔹 What Methods Does @dataclass Generate?

# By default, it generates:

# Method	Purpose
# __init__	Constructor
# __repr__	String representation
# __eq__	Object comparison
# __hash__	If applicable
# 🔹 Dataclass Parameters (VERY IMPORTANT)
@dataclass(
    init=True,
    repr=True,
    eq=True,
    order=False,
    frozen=False
)
class User:
    name: str
    age: int

# Explanation:

# init → Generate __init__

# repr → Generate __repr__

# eq → Generate __eq__

# order → Enables <, <=, >, >=

# frozen → Makes object immutable

# 🔹 Frozen Dataclass (Immutable)
@dataclass(frozen=True)
class Config:
    host: str
    port: int


# ❌ Cannot modify attributes
# ✔ Thread-safe
# ✔ Hashable

# 🔹 Default Values & field()
from dataclasses import field

@dataclass
class Employee:
    name: str
    skills: list = field(default_factory=list)


# ⚠️ Why default_factory?

# Prevents mutable default arguments sharing across instances.

# 🔹 __post_init__ (Very Common Interview Question)

# Used when extra logic is needed after __init__.

@dataclass
class Product:
    price: float

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("Price cannot be negative")


# ✔ Validation
# ✔ Derived attributes

# 🔹 Dataclass vs NamedTuple
# Dataclass	NamedTuple
# Mutable by default	Immutable
# Supports methods	Limited
# Better for business logic	Lightweight
# 🔹 Dataclass vs Regular Class
# Dataclass	Normal Class
# Less boilerplate	More code
# Auto-generated methods	Manual
# Data-centric	Logic-centric
# 🔹 Dataclass vs Pydantic Model (Client-level question)
# Dataclass	Pydantic
# Standard library	External library
# No runtime validation	Strong validation
# Lightweight	API-ready
# Faster	Slight overhead

# ✔ Use dataclass for internal models
# ✔ Use Pydantic for APIs

# 🔹 Inheritance with Dataclass
@dataclass
class Person:
    name: str

@dataclass
class Employee(Person):
    emp_id: int


# ✔ Fully supported
# ✔ Follows MRO

# 🔹 How Dataclass Works Internally (Advanced)

# Answer:

# The @dataclass decorator inspects class annotations (__annotations__) and dynamically generates special methods and injects them into the class at runtime.

# 🔹 When Should You Use Dataclass?

# ✔ DTOs (Data Transfer Objects)
# ✔ Configuration objects
# ✔ API request/response models
# ✔ Internal data containers

# ❌ Avoid for heavy business logic classes

# 🔹 Common Interview Questions & Answers
# Q: Can dataclasses be mutable?

# Yes, mutable by default.

# Q: Can dataclasses be hashable?

# Yes, when frozen=True.

# Q: Can we override auto-generated methods?

# Yes, manual methods take priority.

# Q: Are dataclasses faster?

# Slightly faster than manual classes due to reduced overhead.

# 🔹 Real-World Example (Client Friendly)
@dataclass
class APIResponse:
    status: str
    data: dict
    error: str = None


# Used for:
# ✔ API responses
# ✔ Service-to-service communication

# 🔥 One-Line Interview Summary

# Dataclasses provide a clean, efficient way to define data-centric classes with minimal boilerplate while maintaining readability and performance.

