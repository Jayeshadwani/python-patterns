from day01 import describe, to_int

assert describe(5) == "int"
assert describe("hi") == "str"


assert describe(4.3) == "float"
assert describe(True) == "bool"
assert describe(None) == "NoneType"
assert describe([]) == "list"

assert describe(None) == "NoneType"
assert describe([]) == "list"

assert to_int("42") == 42
assert to_int(" 7 ") == 7
assert to_int("abc") == None
assert to_int("3.9") == None
assert to_int(3.9) == 3
assert to_int(None) == None
assert to_int(True) == 1
assert to_int(float("inf")) == None


print("All tests passed")
