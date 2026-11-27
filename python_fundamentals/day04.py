def rotate_list(items: list[int], k: int) -> list[int]:

    # if len(items) < 2:
    #     return items[:]

    # last_to_first = k > 0
    # rotations = k % len(items) if k > len(items) else k
    # new_list = items[:]

    # # print(rotations)

    # if last_to_first:
    #     for _ in range(rotations):
    #         last_ele = new_list.pop()
    #         # print(new_list, last_ele)
    #         new_list.insert(0, last_ele)
    #         # print(new_list, last_ele)
    # else:
    #     for _ in range(rotations * -1):
    #         first_ele = new_list.pop(0)
    #         # print(new_list, first_ele)
    #         new_list.append(first_ele)
    #         # print(new_list, first_ele)

    # return new_list

    if not items:
        return []
    k %= len(items)
    return items[-k:] + items[:-k]


def second_largest(numbers: list[int]) -> int:
    max_val, second_max_val = float("-inf"), float("-inf")

    for n in numbers:
        if n > max_val:
            second_max_val = max_val
            max_val = n
        elif second_max_val < n < max_val:
            second_max_val = n

    if second_max_val == float("-inf"):
        return None

    return second_max_val


def dedupe_keep_order(items: list[int]) -> list[int]:
    dup_map = {}
    for i in items:
        if i not in dup_map:  # O(1) lookup due to hash
            dup_map[i] = i

    return list(dup_map.keys())  # O(N), N is length of list, O(N) space

    # Approach 2, using lists, as lists maintain the order
    new_list = []
    for i in items:
        if i not in new_list:  # this is expensive in bigger list
            new_list.append(i)

    return new_list


if __name__ == "__main__":
    res = rotate_list([1, 2, 3, 4, 5], -1)
    # res = second_largest([3, 1, 4, 1, 5])
    # res = dedupe_keep_order([3, 1, 3, 2, 1])

    print(res)
