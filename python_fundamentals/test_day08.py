import types

from day08 import squares_of_evens, fib, flatten, running_total

assert squares_of_evens([1, 2, 3, 4]) == [4, 16]
assert squares_of_evens([]) == []
assert squares_of_evens([1, 3, 5, 7]) == []
assert squares_of_evens([1, -2, 3, 4, 5, 6]) == [4, 16, 36]

assert list(fib(7)) == [0, 1, 1, 2, 3, 5, 8]
assert type(fib(3)) == types.GeneratorType
iter = fib(10**9)
assert next(iter) == 0

assert flatten([[1, 2], [3], []]) == [1, 2, 3]
assert flatten([]) == []
assert flatten([[], [], []]) == []


assert list(running_total([1, 2, 3, 4])) == [1, 3, 6, 10]
assert list(running_total([])) == []
assert list(running_total([-1, -2, -5])) == [-1, -3, -8]

print("All test passed")
