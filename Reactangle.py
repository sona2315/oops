class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def get_area(self):
        return self.length * self.width

    def get_perimeter(self):
        return 2 * (self.length + self.width)

shape1 = Rectangle(4, 5)
print(f"Area: {shape1.get_area()} | Perimeter: {shape1.get_perimeter()}")