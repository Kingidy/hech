import math

class Circle:
   
    def __init__(self, radius):
        self.radius = radius

 
    def area(self):
        return math.pi * (self.radius ** 2)

   
    def perimeter(self):
        return 2 * math.pi * self.radius


circle1 = Circle(5)
circle2 = Circle(10)

print(f"Circle 1 - Radius: {circle1.radius}")
print(f"Area: {circle1.area():.2f}")
print(f"Perimeter: {circle1.perimeter():.2f}")
print("-" * 30)
print(f"Circle 2 - Radius: {circle2.radius}")
print(f"Area: {circle2.area():.2f}")
print(f"Perimeter: {circle2.perimeter():.2f}")