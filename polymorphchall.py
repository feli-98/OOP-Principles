class Car:
    def move(self):
        return "Driving"

class Plane:
    def move(self):
        return "Flying"

class Train:
    def move(self):
        return "Choo choo sound... Running on tracks"

vehicles = [Car(), Plane(), Train()]

for v in vehicles:
    print(v.move())
