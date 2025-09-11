# in-class exercise 1
"""
    Step 1: Define class Vector
- __init__: constructor with x, y
- __add__ for vector addition
- __sub__ for vector subtraction
- __eq__ for equality check
- __str__ for “(x, y)” format
"""
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    def __str__(self):
        return f"({self.x}, {self.y})"
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

"""
    Step 2: Tasks
    A. Create two vectors v1 = Vector(1,2)
    and v2 = Vector(3,4). Test +, -, and
    ==.
    B. Add the following operator overloads:
    • __mul__(self, scalar) → scalar
    multiplication (Vector * number).
"""

v1 = Vector(1, 2)
v2 = Vector(3, 4)
print("v1 + v2 = ", v1 + v2)
print("v1 - v2 = ", v1 - v2)
print("v1 == v2 ?", v1 == v2)

# in-class exercise 2
"""
    Step 1: Define class Temperature
    • Class attribute: unit = “Celsius”
    • Instance attribute: value (set in __init__)
    • Instance method: display() → prints value
    with the unit
    • Class method: change_unit(cls,
    new_unit) → updates the class attribute
    unit
    • Static method: to_fahrenheit(celsius)
    → converts celsius to fahrenheit
"""

class Temperature:
    unit = "Celcius"

    def __init__(self, value):
        self.value = value

    def display(self):
        return f"{self.value}{Temperature.unit}"

    @classmethod
    def change_unit (cls, new_unit):
        cls.unit = new_unit

    @staticmethod
    def to_fahrenheit(celcius):
        return celcius * 9/5 + 32

"""
    Step 2: Practice tasks
    A. Create a Temperature object of value 100.
    Display it.
    B. Convert 100°C to Fahrenheit using the static
    method.
    C. Change the unit to “Kelvin” and display again.
    D. Why did all objects’ display change after
    change_unit()?
"""

temperature = Temperature(100)
print("Temperature is " + temperature.display())
print("Fahrenheit temperature is " + Temperature.to_fahrenheit(temperature.value))
Temperature.change_unit("Kelvin")
print("Changing the unit to Kelvin : " + temperature.display())
print("Why did all objects' display change after change_unit? :" + "Cause unit variable shares its data as class attribute")



