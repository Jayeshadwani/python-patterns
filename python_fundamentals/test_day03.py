from day03 import fizzbuzz, count_vowels, is_prime

assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
assert fizzbuzz(15) == [
    "1",
    "2",
    "Fizz",
    "4",
    "Buzz",
    "Fizz",
    "7",
    "8",
    "Fizz",
    "Buzz",
    "11",
    "Fizz",
    "13",
    "14",
    "FizzBuzz",
]
assert fizzbuzz(0) == []


assert count_vowels("Hello World") == 3
assert count_vowels("") == 0
assert count_vowels("rhythm") == 0
assert count_vowels("AEIOU") == 5
assert count_vowels("aaaaaaaaaaaaaaaaaaa") == 19


assert is_prime(2) is True
assert is_prime(0) is False
assert is_prime(1) is False
assert is_prime(-2) is False
assert is_prime(97) is True
assert is_prime(18) is False


print("All tests passed")
