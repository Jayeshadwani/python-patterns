from day06 import average, build_url, append_to

assert average([1, 2, 3]) == 2
assert average([1]) == 1
assert average([]) == None
assert average([1, 2]) == 1.5
assert average([1, -1]) == 0

assert (
    build_url("https://api.x.com", "v1", "users", page=2, limit=10)
    == "https://api.x.com/v1/users?limit=10&page=2"
)
assert build_url("https://api.x.com", "v1", "users") == "https://api.x.com/v1/users"
assert build_url("https://api.x.com/", "v1/", "users/") == "https://api.x.com/v1/users"


assert append_to(1) == [1]
assert append_to(2) == [2]
existing_list = [1]
returned_list = append_to(1, existing_list)
assert returned_list is existing_list
assert returned_list == [1, 1]


print("All tests passed")
