from day05 import word_count, find_duplicates, group_by_length

assert word_count("the cat and the hat") == {"the": 2, "cat": 1, "and": 1, "hat": 1}
assert word_count("what is What!!") == {"what": 2, "is": 1}
assert word_count("not to           worry! when I'm here") == {
    "not": 1,
    "to": 1,
    "worry": 1,
    "when": 1,
    "i'm": 1,
    "here": 1,
}
assert word_count("                 ") == {}
assert word_count("!!!!!?????") == {}
assert word_count("") == {}


# find_duplicates testcases
assert find_duplicates([1, 2, 2, 3, 3, 3]) == {2, 3}
assert find_duplicates([1, 1, -1]) == {1}
assert find_duplicates([1, 2, 3]) == set()
assert find_duplicates([]) == set()
assert find_duplicates([3, 2, 1, -1, -1]) == {-1}


# group_by_length testcases
assert group_by_length(["a", "bb", "c", "dd"]) == {1: ["a", "c"], 2: ["bb", "dd"]}
assert group_by_length(["bbb", "aaa", "b", "a", "c", "dd"]) == {
    1: ["b", "a", "c"],
    2: ["dd"],
    3: ["bbb", "aaa"],
}
assert group_by_length([" ", " ", "  ", "  ", "", ""]) == {
    1: [" ", " "],
    2: ["  ", "  "],
}
assert group_by_length([]) == {}
assert type(list(group_by_length(["a", "bb", "c", "dd"]).values())[0]) == list
assert type(list(group_by_length(["a", "bb", "c", "dd"]).keys())[0]) == int
