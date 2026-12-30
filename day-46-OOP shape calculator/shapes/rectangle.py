from shapes.shapes import Shape

class Rectangle(Shape):
    def __init__(self,length,width):
        if length<=0:
            raise ValueError("Length must be greater than zero")
        if width<=0:
            raise ValueError("Width must be greater than zero")
        self.length=length
        self.width=width


    def calculate_area(self):
        return self.length*self.width

    def calculate_perimeter(self):
        return 2*(self.length+self.width)