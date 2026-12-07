import copy
import threading
import multiprocessing


def run_processes(n):
    p1 = multiprocessing.Process(target=cpu_task, args=(n,))
    p2 = multiprocessing.Process(target=cpu_task, args=(n,))
    start = time.perf_counter()
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    return time.perf_counter() - start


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


import time
import threading


def cpu_task(n):
    total = 0
    for i in range(n):
        total += i


def run_sequential(n):
    start = time.perf_counter()
    cpu_task(n)
    cpu_task(n)
    return time.perf_counter() - start


def run_threaded(n):
    t1 = threading.Thread(target=cpu_task, args=(n,))
    t2 = threading.Thread(target=cpu_task, args=(n,))
    start = time.perf_counter()
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    return time.perf_counter() - start


N = 20_000_000


if __name__ == "__main__":
    # print("sequential:", run_sequential(N))
    # print("threaded:  ", run_threaded(N))
    print("processes: ", run_processes(N))
