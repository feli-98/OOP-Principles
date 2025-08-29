# train.py
from vehicle import Vehicle

class Train(Vehicle):
    def __init__(self, wheels: int, capacity: int, train_type: str, speed: float):
        super().__init__(wheels, capacity)
        self.train_type = train_type
        self.speed = speed   # PUBLIC ATTRIBUTE

    def display_info(self) -> str:
        base = super().display_info()
        return f"{base}\nIt is a {self.train_type} train moving at {self.speed} km/h."
