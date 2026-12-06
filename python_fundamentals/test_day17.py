from day17 import top_k, group_anagrams, fib_memo, last_n

assert top_k(["a", "b", "a", "c", "a", "b"], 2) == [("a", 3), ("b", 2)]
assert top_k(["a", "b", "a", "b", "a", "b"], 2) == [("a", 3), ("b", 3)]
assert top_k([], 1) == []
assert top_k(["a", "b", "a", "c"], 4) == [("a", 2), ("b", 1), ("c", 1)]


groups = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
assert groups == [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
assert group_anagrams([]) == []


assert fib_memo(10) == 55
assert fib_memo(50) == 12586269025
assert fib_memo.cache_info().hits > 0


assert last_n(range(10), 3) == [7, 8, 9]
assert last_n(range(5), 6) == list(range(5))
assert last_n(range(0, 0), 1) == []
assert last_n(range(10), 0) == []


print("All tests passed")
