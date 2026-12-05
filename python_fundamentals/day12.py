class InsufficientFunds(Exception):
    pass


class BankAcoount:

    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance
        self.history = []

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        """Amount must be positive else raises ValueError. Adds it, records(deposit,amount) returns the new balance."""

        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._balance += amount
        self.history.append(("deposit", amount))
        return self._balance

    def withdraw(self, amount):
        """Amount must be positive else raises ValueError. If the exceeds the balance raise InsufficientFunds and change nothin. Otherwise record(withdraw, amount) and return the new balance."""

        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self._balance:
            raise InsufficientFunds(f"balance {self._balance} is less than {amount}")

        self._balance -= amount
        self.history.append(("withdraw", amount))
        return self._balance

    @classmethod
    def from_dict(cls, data):
        """Classmethod. Uses data["owner"] and data.get('balance', 0)."""
        return cls(data["owner"], data.get("balance", 0))
