import math
from day13 import Shape, Rectangle, Square, Circle, Vector, Task

assert Rectangle(2, 3).area() == 6
assert Square(4).area() == 16
assert issubclass(Square, Rectangle) == True
assert issubclass(Square, Shape) == True
assert math.isclose(Circle(1).area(), math.pi) == True
assert Rectangle(2, 3).describe() == "Rectangle with area 6.00"

try:
    Shape()
    raise AssertionError("Expected TypeError")
except TypeError:
    pass

assert Vector(1, 2) + Vector(3, 4) == Vector(4, 6)
assert repr(Vector(1, 2)) == "Vector(1, 2)"
assert Vector(1, 2) != Vector(2, 1) and Vector(2, 1) != Vector(1, 2)
# TODO: A set of two equal vectors has length 1
assert len({Vector(1, 2), Vector(1, 2)}) == 1

assert Task("a") == Task("a")
assert Task("a") != Task("a", done=True)
task_a = Task("a", tags=["a"])
task_b = Task("b")

# TODO: tow tasks do not share a tags list
assert task_b.tags != task_a.tags
repr(Task("a")) == "Task(title='a', done=False, tags=[])"


print("All tests passed")
