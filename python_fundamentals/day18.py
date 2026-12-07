import copy


def shallow(nested):
    """A shallow copy of the nested structure."""
    copy = nested.copy()
    return copy


def deep(nested):
    """A deep copy of the nested structure."""
    return copy.deepcopy(nested)


def equal_but_distinct():
    """Returns two objects that compre equal but are different objects."""
    a = [1, 2, 3]
    b = [1, 2, 3]

    return a, b


def is_hashable(obj):
    """True if hash(obj) works."""
    try:
        hash(obj)
        return True
    except TypeError as e:
        return False


def count_unique_objects(items):
    """Number of distinct objects by identity. [x, x, [1]] is 2 even though all three are equal."""
    seen = set()
    c = 0
    for item in items:
        item_id = id(item)
        if item_id not in seen:
            c += 1
            seen.add(item_id)
    return c


if __name__ == "__main__":
    a = {}
    x, y, z = {}, a, a
    count_unique_objects([x, y, z])
