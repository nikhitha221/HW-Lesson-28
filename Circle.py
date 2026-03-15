import math
class circle():
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2
    
    def circumfrence(self):
        return 2 * math.pi * self.radius
    
rad = int(input("Enter the radius of the circle: "))
object = circle(rad)

print("The area of the circle is", object.area())
print("The circumfrence of the circle is", object.circumfrence())