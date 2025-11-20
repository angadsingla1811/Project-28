#A class circle and making its area and perimeter
import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

    def perimeter(self):
        return 2 * math.pi * self.radius

radius = float(input("Enter the radius: "))

circle = Circle(radius)

print("Area:", circle.area())
print("Perimeter:", circle.perimeter())
