class BankAccount:
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self._history = []
        self.is_active = is_active
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active and hasattr(self, "_balance"):
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمی تواند منفی باشد")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} |موجودی : {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return BankAccount(f"{self.owner} & {other.owner}",
                           self.balance + other.balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0


def main():
    print("--- 1. Create account ---")
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    print("--- 2. Transactions ---")
    account.deposit(2000)
    account.withdraw(1000)
    account += 500
    print(account.history)
    print("Number of transactions:", len(account))
    print("First transaction:", account[0])

    print("--- 3. Validation ---")
    try:
        account.balance = -500
    except ValueError as e:
        print("Error:", e)
    try:
        account.withdraw(100000)
    except ValueError as e:
        print("Error:", e)

    print("--- 4. Second account ---")
    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    print("--- 5. Comparison ---")
    print(account == acc2)
    print(account > acc2)

    print("--- 6. Addition ---")
    acc3 = account + acc2
    print(acc3)

    print("--- 7. Close account ---")
    account.close_account()
    try:
        account.deposit(1000)
    except ValueError as e:
        print("Error:", e)

    print("--- 8. Conversion and status ---")
    print(float(account))
    if account:
        print("Account is active and has funds")
    else:
        print("Account is inactive or has no funds")
if __name__ == "__main__":
    main()
