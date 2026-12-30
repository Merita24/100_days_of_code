from shapes.circle import Circle
from shapes.rectangle import Rectangle
from shapes.triangle import Triangle

circle=Circle(7)
rectangle=Rectangle(10,5)
triangle=Triangle(6,8)


shapes=[circle,rectangle,triangle]

print("GEOMETRIC SHAPE CALCULATOR")

for shape in shapes:
    print(f"Shape:{shape.__class__.__name__}")
    print(f"Area:{shape.calculate_area()}")
    print(f"Perimeter:{shape.calculate_perimeter()}")