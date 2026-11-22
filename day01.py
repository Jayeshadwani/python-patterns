def describe(value):
    return type(value).__name__


def to_int(value):
    try:
        int_val = int(value)
        return int_val
    except Exception:
        return None
