from collections import Counter, defaultdict, deque
from functools import lru_cache


def top_k(words: list[str], k: int) -> list[str]:
    """List of (word,count) for the k most common words. Ties keep first-seen order."""
    return Counter(words).most_common(k)


def group_anagrams(words: list[str]) -> list[list[str]]:
    """List of groups (lists) of words that are anagrams. Groups and the words inside them keep first-seen order."""
    key_map = defaultdict(list)
    for w in words:
        sorted_w = sorted(w)  # returns sorted("aca") = list of individual characters
        key_map["".join(sorted_w)].append(w)

    return list(key_map.values())


@lru_cache(maxsize=None)
def fib_memo(n):
    """Fibonacci with caching(fib(0)=0, fib(1)=1). It must expose cache_info()"""

    if n < 2:
        return n

    return fib_memo(n - 1) + fib_memo(n - 2)


# print(fib_memo.cache_info())


def last_n(iterable, n) -> list[int]:
    """The last n items as a list, without ever holding more than n in memory."""
    q = deque(maxlen=n)

    q.extend(list(iterable)[-n:])
    print(q)

    return list(q)
