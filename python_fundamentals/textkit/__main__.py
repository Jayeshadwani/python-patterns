# TODO: make `python -m textkit Hello World` print: hello-world

from textkit.text import slugify, count_words
from .text import slugify

# how to collect command line arguments in a package? use sys.argv
import sys

# print(sys.argv[1:])  # prints the list of command line arguments passed to the script

print(slugify(" ".join(sys.argv[1:])))
