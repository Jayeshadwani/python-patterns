def squares_of_evens(numbers: list[int]) -> list[int]:
    """List of the squares of the even numbers, in order"""
    return [x**2 for x in numbers if x % 2 == 0]


def fib(n):
    "Generator yeilding the first n Fibonacci numbers: 0,1,1,2,3,5.."
    a, b = 0, 1
    for i in range(n):
        if i < 2:
            yield i
        else:
            yield a + b
            a, b = b, b + a


def flatten(nested: list[list[int]]) -> list[int]:
    """Flatten one level of nesting into a single list."""
    return [item for x in nested for item in x]  # one level comprehension


def running_total(numbers: list[int]):
    """Generator yielding the cumulative sum after each item."""
    total = 0
    for x in numbers:
        total += x
        yield total


if __name__ == "__main__":
    iter = running_total([5, 4, 5, 6, 7, 8, 9])
    print(list(iter))

    iter = fib(10)
    print(list(iter))
