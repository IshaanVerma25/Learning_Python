from my_abstract_class import Shape
class Square(Shape) : 
    def __init__(self, side) : 
        self.side = side

    def area(self) : 
        return self.side ** 2

class Rectangle(Shape):
    def __init__(self, length, breadth) : 
        self.length = length
        self.breadth = breadth
   
    def area(self) : 
        return self.length * self.breadth

class Circle(Shape) : 
    def __init__(self, radius) : 
        self.radius = radius

    def area(self) : 
        return self.radius ** 2 * 3.14

s1 = Square(5)
r1 = Rectangle(6, 5)
print(s1.area())
print(r1.area())

c1 = Circle(2) #without the area() method also we are able to instantiate the Circle class

'''But when we have inherited the abstract Shape class; now we wont be able to even 
instantiate the Circle class without having the area method. So now, before 
calling the Circle class let us implement the area() method in it.'''

