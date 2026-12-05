import os, tempfile
from day14 import load_scores, Stack, batched

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "scores.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write("ana,90\n\nbob, 75\nbad line\ncara,x\ndan,60,extra\n")
    scores, bad = load_scores(p)
    
    assert scores == {"ana": 90, "bob": 75}
    # TODO: bad holds teh three malformed lines, in file order


s = Stack()
s.push(1)
s.push(2)
assert s.pop() == 2 and s.peek() == 1 and len(s) == 1

s2 = Stack()
try:
    s2.pop()
    raise AssertionError("Expected IndexError")
except IndexError:
    pass

try:
    s2.peek()
    raise AssertionError("Expected IndexError")
except IndexError:
    pass

assert list(batched(range(5), 2)) == [[0, 1], [2, 3], [4]]

for i in (4, 0):
    try:
        list(batched(range(3), i))
        raise AssertionError("Expected ValueError")
    except ValueError:
        pass


print("All tests passed")
