def mean(values: list[float]) -> float | None:
    """Arithmetic mean, or None for an empty list"""
    if not values:
        return None
    return sum(values) / len(values)


def median(values: list[float]) -> float | None:
    """Middle value; for even lengths the average of the two middle values. None for empty. Must not modify the input."""
    if not values:
        return None

    is_odd_len = True if len(values) % 2 != 0 else False
    mid_idx = len(values) // 2
    sorted_values = sorted(values)
    print(mid_idx, sorted_values)

    if is_odd_len:
        return sorted_values[mid_idx]

    mid_1, mid_2 = mid_idx, mid_idx - 1  # 0 based indexing
    return (sorted_values[mid_1] + sorted_values[mid_2]) / 2


def clamp(x: float, lo: float, hi: float) -> float:
    """x limited to the range lo..hi lo > hi raises ValueError"""
    if lo > hi:
        raise ValueError("lo should be less than hi")
    # elif x > hi:
    #     return hi
    # elif x < lo:
    #     return lo

    # return x

    return max(lo, min(x, hi))
