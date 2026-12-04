import subprocess
import sys

from textkit.text import slugify, count_words

assert slugify("Hello, World!") == "hello-world"
assert slugify("Hello        World!") == "hello-world"
assert slugify("hello-world") == "hello-world"
assert slugify("hello---world") == "hello-world"
assert slugify("") == ""
assert slugify("!@#$%") == ""


assert count_words("one two three") == 3
assert count_words("") == 0
assert count_words("               ") == 0
assert count_words("one  two") == 2

# Run the package as a program
result = subprocess.run(
    [sys.executable, "-m", "textkit", "Hello", "World"], capture_output=True, text=True
)


print("All test passed!")
