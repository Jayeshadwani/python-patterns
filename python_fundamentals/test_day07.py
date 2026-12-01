from day07 import top_n_words, is_anagram, chunk

text = "the cat and the hat and the bat"
text2 = "hello world"
text3 = "the logic has to make sense, not arguments. The Logic gives reliability and confidence to move ahead."

assert top_n_words(text, 2) == [("the", 3), ("and", 2)]
assert top_n_words(text3, 2) == [("logic", 2), ("the", 2)]
assert top_n_words("", 4) == []
assert top_n_words(text2, 100) == [("hello", 1), ("world", 1)]


assert is_anagram("Listen", "silent") == True
assert is_anagram("        ", "         ") == False
assert is_anagram("abcd", "dcba") == True
assert is_anagram("abcd", "dcbaa") == False
assert is_anagram("helloworld", "world") == False

assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
assert chunk([1, 2, 3, 4, 5], 6) == [[1, 2, 3, 4, 5]]
assert chunk([], 1) == []
assert chunk([], -1) == []  # raises error
res = chunk([1, 2, 3], 0)  # how to check whether ValueError was raised
