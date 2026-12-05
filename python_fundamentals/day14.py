def load_scores(path):
    """Read 'name, score' lines. Skip blank lines. Returns(dict name -> int score, list of malformed non-blank lines).
    A line is malformed if it doesn't have exactly tow fields or the score isn't an integer.
    """
    res = {}
    malformed = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f.readlines():
            if line.strip():
                l = line.strip().split(",")
                if len(l) == 2:
                    try:
                        name, score = l
                        int_score = int(score)
                        res[name] = int_score
                    except ValueError:
                        malformed.append(line)
                        continue
        return res, malformed


class Stack:
    """push(item), pop(), peek(), len(). pop/peek on an empty stack raise IndexError."""

    def __init__(self):
        self.items = []

    def push(self, item):
        return self.items.append(item)

    def pop(self):
        if len(self.items) == 0:
            raise IndexError("Stack is empty")
        return self.items.pop()

    def peek(self):
        if len(self.items) == 0:
            raise IndexError("Stack is empty")
        return self.items[-1]

    def __len__(self):
        return len(self.items)


def batched(iterable, n):
    """Generator yeilding lists of n items; the last list may be shorter than n; n<1 raises ValueError."""
    if n < 1:
        raise ValueError("n must be greater than 1")
    if n > len(iterable):
        raise ValueError("n larger than length of iterable")

    new_list = []

    for item in iterable:
        new_list.append(item)
        if len(new_list) == n:
            yield new_list
            new_list = []

    if new_list:
        yield new_list

    # return list(iterable)
