from day12 import BankAcoount, InsufficientFunds

acct = BankAcoount("Asha", 100)
acct2 = BankAcoount("Bipasha", 200)

assert acct.owner == "Asha" and acct.balance == 100
assert acct.deposit(50) == 150
assert acct.withdraw(30) == 120
assert acct.history == [("deposit", 50), ("withdraw", 30)]
assert acct2.history == []

try:
    acct2.deposit(0)
    raise AssertionError("Expected ValueError")
except ValueError:
    pass

try:
    acct2.withdraw(-5)
    raise AssertionError("Expected ValueError")
except ValueError:
    pass


try:
    acct2.withdraw(210)
    raise AssertionError("Expected InsufficientFunds Error")
except InsufficientFunds as e:
    assert acct2.balance == 200

try:
    acct.balance = 5
    raise AssertionError("Expected AttributeError")
except AttributeError:
    pass

assert BankAcoount.from_dict({"owner": "Ravi"}).balance == 0

print("All tests passed!!")
