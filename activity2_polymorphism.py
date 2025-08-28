class Vehicle:
    def move(self):
        pass   # to be defined differently in subclasses


class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road")


class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky")


class Bicycle(Vehicle):
    def move(self):
        print("🚴 Pedaling on the street")


# Polymorphism in action
vehicles = [Car(), Plane(), Bicycle()]

for v in vehicles:
    v.move()   # Each class runs its own version of move()
