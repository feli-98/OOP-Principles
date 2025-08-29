# vehicle.py
class Vehicle:
    def __init__(self, wheels: int, capacity: int):
        self.wheels = wheels
        self.capacity = capacity

    def display_info(self) -> str:
        return f"This vehicle has {self.wheels} wheels and can carry {self.capacity} people."
