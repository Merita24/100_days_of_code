from shapes.shapes import Shape

class Triangle(Shape):
    def __init__(self,base,height):
        if base<=0:
            raise ValueError("Base must be greater than zero")
        if height<=0:
            raise ValueError("Height must be greater than zero")
        self.base=base
        self.height=height


    def calculate_area(self):
        return 0.5*self.base*self.height

    def calculate_perimeter(self):
        return self.base+self.height+((self.base**2+self.height**2)**0.5)