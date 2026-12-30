import math
from shapes.shapes import Shape

class Circle(Shape):
    def __init__(self,radius):
        if radius<=0:
            raise ValueError("Radius must be greater than zero")
        self.radius=radius


    def calculate_area(self):
        return math.pi*self.radius**2


    def calculate_perimeter(self):
        return 2*math.pi*self.radius


    
    