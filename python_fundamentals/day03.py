import math


def fizzbuzz(n: int) -> list[str]:
    o = []
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            o.append("FizzBuzz")
        elif i % 3 == 0:
            o.append("Fizz")
        elif i % 5 == 0:
            o.append("Buzz")
        else:
            o.append(str(i))

    return o


def count_vowels(text: str) -> int:
    # create a dict from str
    vowels_map = {"a": "a", "e": "e", "i": "i", "o": "o", "u": "u"}
    count = 0
    for c in text.lower():
        if c in vowels_map:
            count += 1

    return count


def is_prime(n: int) -> bool:
    if n < 2:
        return False

    for i in range(2, math.ceil(math.sqrt(n))):
        if n % i == 0:
            return False

    return True
