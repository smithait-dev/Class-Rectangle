class Rectangle:
    def __init__(self,width,height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
obj=Rectangle(int(input("Enter the width of the rectangle: ")), int(input("Enter the height of the rectangle: ")))
print("Area of rectangle:", obj.area())
print("Perimeter of rectangle:", obj.perimeter())
