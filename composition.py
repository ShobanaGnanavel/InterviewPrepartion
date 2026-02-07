# 1️⃣ What is Composition?

# Definition:

# Composition is a design principle where a class is built using objects of other classes rather than inheriting from them.
# In simple terms: “Has-a” relationship instead of “is-a” relationship.

# Example:
class Engine:
    def start(self):
        print("Engine started")

class Car:
    def __init__(self):
        self.engine = Engine()  # Car has an Engine
    
    def start_car(self):
        self.engine.start()
        print("Car is ready to go")

c = Car()
c.start_car()


# Explanation:

# Car has-an Engine → Composition

# Car can use Engine functionality without inheriting from it

# 🔹 2️⃣ Composition vs Inheritance
# Feature	Inheritance	Composition
# Relationship	“Is-a”	“Has-a”
# Coupling	Tight	Loose
# Flexibility	Less flexible	More flexible
# Reusability	Limited	High
# Override	Use polymorphism	Delegate to composed object
# Example of Inheritance (for comparison)
class Vehicle:
    def start(self):
        print("Vehicle started")

class Car(Vehicle):  # Car is-a Vehicle
    pass

c = Car()
c.start()


# Observation:

# Inheritance = Car is-a Vehicle

# Changes in Vehicle might impact Car → Tight coupling

# 🔹 3️⃣ Composition over Inheritance (Principle)

# Definition:

# “Favor composition over inheritance” means use object composition instead of extending classes whenever possible.
# This reduces tight coupling, increases flexibility, and improves maintainability.

# Why Composition over Inheritance?

# Flexibility: You can change behavior at runtime by swapping objects.

# Loose coupling: Changes in one class don’t break other classes.

# Avoids deep inheritance trees: Deep hierarchies are hard to maintain.

# Better reuse: You can reuse components without forcing a rigid hierarchy.

# Example (Composition over Inheritance)
class Engine:
    def start(self):
        print("Engine started")

class ElectricEngine(Engine):
    def start(self):
        print("Electric engine started silently")

class Car:
    def __init__(self, engine):
        self.engine = engine  # Injected engine

    def start_car(self):
        self.engine.start()
        print("Car is ready")

# Using composition
electric_car = Car(ElectricEngine())
electric_car.start_car()

# Swap engine easily
normal_car = Car(Engine())
normal_car.start_car()


# Observation:

# Behavior of Car can be changed by injecting a different Engine.

# No need for multiple subclasses (ElectricCar, DieselCar) → more maintainable.

# 🔹 4️⃣ When to Use Composition

# When behavior can vary at runtime

# When you want to avoid rigid inheritance hierarchies

# When multiple classes need to share functionality without being tightly coupled

# 🔹 5️⃣ Interview-Ready Answer (Concise)

# Composition is a “has-a” relationship where one class contains objects of other classes.
# “Composition over inheritance” is a design principle that favors using composition for flexibility and maintainability instead of relying on deep inheritance hierarchies.
# It reduces coupling, increases code reuse, and allows dynamic behavior changes.

class Employee:
    def __init__(self, name):
        self.name = name

class Department:
    def __init__(self, employee):
        self.employee = employee   # aggregation

emp = Employee("Shobana")
dept = Department(emp)

# 📌 If Department is deleted, Employee still exists.
# 2️⃣ Real-World Example 🏢
# University has Student
# Students can exist without the University
# If University closes, students still exist → Aggregation


# Aggregation = uses
# Composition = owns
# Inheritance = is