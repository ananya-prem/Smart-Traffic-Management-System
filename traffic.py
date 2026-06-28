import random

class TrafficSignal:

    def __init__(self, name):
        self.name = name
        self.vehicles = random.randint(5, 30)
        self.green_time = 30

    def calculate_time(self):
        self.green_time = 20 + self.vehicles
        return self.green_time

    def display(self):
        print(f"{self.name}")
        print(f"Vehicles : {self.vehicles}")
        print(f"Green Time : {self.green_time} sec")
        print("-" * 30)