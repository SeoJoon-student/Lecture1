from abc import ABC, abstractmethod
import math
"""
    In-class exercise 1, week 3
"""

# TODO: Write code for Shape3D with concrete and abstract methods.
class Shape3D(ABC):

# TODO: Write code for volume method.
    @abstractmethod
    def volume(self):
        pass

# TODO: Write code for surface_area method.
    @abstractmethod
    def surface_area(self):
        pass

# TODO: Write code for describe method. You can simply print out the instance\'92s class name and its parameter(s).
    def describe(self):
            print(f"This is a {self.__class__.__name__} with attributes {self.__dict__}")

# TODO: Write code for subclass Cube.


class Cube(Shape3D):
# TODO: Complete the initializer method.
    def __init__(self, s):
        self.s = s

# TODO: Write code for volume method.
    def volume(self):
        return self.s ** 3

# TODO: Write code for surface_area method.
    def surface_area(self):
        return 6.0 * self.s ** 2

# TODO: Implement subclass Sphere
class Sphere(Shape3D):
# TODO: Complete the initializer method.
    def __init__(self, r):
        self.r = r

# TODO: Write code for volume method.
    def volume(self):
        return 4.0/3 * math.pi * self.r ** 3

# TODO: Write code for surface_area method.
    def surface_area(self):
        return 4.0 * math.pi * self.r ** 2

# TODO: Implement subclass Cylinder
class Cylinder(Shape3D):
# TODO: Complete the initializer method.
    def __init__(self, r, h):
        self.r = r
        self.h = h

# TODO: Write code for volume method.
    def volume(self):
        return math.pi * self.r ** 2 * self.h

# TODO: Write code for surface_area method.
    def surface_area(self):
        return 2 * math.pi * self.r * self.h + 2 * math.pi * self.r ** 2

# TODO: Instantiate three different objects.
shapes = [
    Cube(2),
    Sphere(3),
    Cylinder(2, 5)
]

for s in shapes:
    s.describe()
    print("Volume:", s.volume())
    print("Surface area:", s.surface_area())
    print("---")

"""
    In-class exercise 2, week 3
"""

"""
    Tasks (1-3):
        1. Create a new class E that inherits from C.
        2. Create class F(B, E). Print F.mro() and explain the
        order.
        3. Try to design a class where Python raises an MRO
        conflict error.
"""

class A:
    def hello(self):
        print("Hello from A")
class B(A):
    def hello(self):
        print("Hello from B")
        super().hello()
class C(A):
    def hello(self):
        print("Hello from C")
        super().hello()

class D(B, C):
    def hello(self):
        print("Hello from D")
        super().hello()

class E(C):
    def hello(self):
        print("Hello from E")
        super().hello()

class F(B, E):
    def hello(self):
        print("Hello from F")
        super().hello()

print(F.mro())
f = F()
f.hello()

try:
    class O:
        pass

    class X(O):
        pass

    class Y(O):
        pass

    class A_(X, Y):
        pass

    class B_(Y, X):
        pass

    class Bad(A_, B_):
        pass

except TypeError as e:
    print("MRO conflict raised as expected:", e)