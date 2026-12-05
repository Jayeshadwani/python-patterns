import math
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


class Shape(ABC):
    """Abstract base class. abstract area(), concrete describe()"""

    def __init__(self, shape):
        self.shape = shape

    @abstractmethod
    def area(): ...

    def describe(self):
        return f"{type(self).__name__} with area {self.area():.2f}"


class Rectangle(Shape):

    def __init__(self, w, h):
        self.width = w
        self.height = h

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)
        self.side = side

    def area(self):
        return self.side**2


class Circle(Shape):
    def __init__(self, r):
        self.radius = r

    def area(self):
        return (self.radius**2) * math.pi


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # TODO: implement this add func
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return isinstance(other, Vector) and (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


@dataclass
class Task:
    title: str
    done: bool = False
    tags: list[str] = field(default_factory=list)
