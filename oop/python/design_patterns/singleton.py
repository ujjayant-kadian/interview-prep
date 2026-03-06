"""
Singleton Pattern

Ensures a class has only one instance and provides a global point of access.

Use cases:
    - Database connection pools
    - Configuration managers
    - Logger instances
"""


class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class DatabaseConnection(metaclass=SingletonMeta):
    def __init__(self, connection_string: str = "default"):
        self.connection_string = connection_string
        self.connected = False

    def connect(self):
        self.connected = True
        print(f"Connected to {self.connection_string}")

    def disconnect(self):
        self.connected = False
        print("Disconnected")


if __name__ == "__main__":
    db1 = DatabaseConnection("postgres://localhost/mydb")
    db2 = DatabaseConnection("postgres://localhost/other")

    print(f"Same instance: {db1 is db2}")  # True
    print(f"Connection string: {db2.connection_string}")  # postgres://localhost/mydb
