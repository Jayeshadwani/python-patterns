from day04 import rotate_list, second_largest, dedupe_keep_order

assert rotate_list([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
assert rotate_list([1, 2, 3, 4, 5], 6) == [5, 1, 2, 3, 4]
assert rotate_list([1, 2, 3, 4, 5], -1) == [2, 3, 4, 5, 1]
assert rotate_list([], 4) == []

assert second_largest([3, 1, 4, 1, 5]) == 4
assert second_largest([1, 1, 1, 1, 1]) == None
assert second_largest([1]) == None
assert second_largest([]) == None
assert second_largest([1, 2]) == 1
assert second_largest([-1, -2, -3, -4]) == -2

assert dedupe_keep_order([3, 1, 3, 2, 1]) == [3, 1, 2]
assert dedupe_keep_order([1, 2, 3, 4]) == [1, 2, 3, 4]
og_list = [1, 2, 3, 4]
new_list = dedupe_keep_order(og_list)
assert og_list == og_list and not new_list is og_list


print("All tests passed")
