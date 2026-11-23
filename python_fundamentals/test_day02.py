from day02 import is_palindrome, reverse_words, format_price

assert is_palindrome("Racecar") is True
assert is_palindrome("hello") is False
assert is_palindrome("Jayesh Adwani!") is False
assert is_palindrome("") is True


assert reverse_words("the quick brown fox") == "fox brown quick the"
assert reverse_words("I   am Jayesh Adwani ") == "Adwani Jayesh am I"
assert reverse_words("    I love Python!      ") == "Python! love I"
assert reverse_words("") == ""


assert format_price(999) == "INR 999.00"
assert format_price(100000) == "INR 100,000.00"
assert format_price(9000, "USD") == "USD 9,000.00"  # assuming 1 USD = 100 INR
assert format_price(100.5) == "INR 100.50"


print("All tests passed")
