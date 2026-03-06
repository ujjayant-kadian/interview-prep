# Object-Oriented Programming

## Four Pillars

### 1. Encapsulation
Bundling data and methods that operate on that data within a single unit (class), restricting direct access to some components.

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance  # protected

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def get_balance(self):
        return self._balance
```

### 2. Abstraction
Hiding complex implementation details and exposing only the necessary interface.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def perimeter(self) -> float: ...
```

### 3. Inheritance
Creating new classes based on existing classes, inheriting their attributes and methods.

```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"
```

### 4. Polymorphism
Objects of different classes responding to the same method call in different ways.

```python
class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

for animal in [Dog("Rex"), Cat("Whiskers")]:
    print(animal.speak())  # each calls its own speak()
```

## SOLID Principles

| Principle | Summary |
|-----------|---------|
| **S** - Single Responsibility | A class should have only one reason to change |
| **O** - Open/Closed | Open for extension, closed for modification |
| **L** - Liskov Substitution | Subtypes must be substitutable for their base types |
| **I** - Interface Segregation | Prefer many small interfaces over one large one |
| **D** - Dependency Inversion | Depend on abstractions, not concretions |

## Design Patterns

Sample implementations are in `python/design_patterns/` and `java/design_patterns/`.

### Creational
| Pattern | Description | Files |
|---------|-------------|-------|
| Singleton | Ensure a class has only one instance | `singleton.py`, `Singleton.java` |
| Factory Method | Delegate instantiation to subclasses | -- |
| Abstract Factory | Create families of related objects | -- |
| Builder | Construct complex objects step by step | -- |

### Structural
| Pattern | Description | Files |
|---------|-------------|-------|
| Adapter | Make incompatible interfaces work together | -- |
| Decorator | Add behavior to objects dynamically | -- |
| Facade | Simplified interface to a complex subsystem | -- |
| Proxy | Placeholder controlling access to an object | -- |

### Behavioral
| Pattern | Description | Files |
|---------|-------------|-------|
| Observer | Notify dependents when state changes | `observer.py`, `Observer.java` |
| Strategy | Swap algorithms at runtime | -- |
| Command | Encapsulate requests as objects | -- |
| Iterator | Sequential access without exposing internals | -- |

Add implementations as you study each pattern. Mark `--` entries with file names once created.
