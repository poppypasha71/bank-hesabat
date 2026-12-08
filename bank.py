from datetime import datetime


class BankError(Exception):
    pass


class Account:
    def __init__(self, owner, account_number, balance=0.0):
        if balance < 0:
            raise BankError("Başlanğıc balans mənfi ola bilməz.")
        self.owner = owner
        self.account_number = account_number
        self.balance = round(float(balance), 2)
        self.transactions = []

    def deposit(self, amount):
        amount = self._check_amount(amount)
        self.balance = round(self.balance + amount, 2)
        self._add_transaction("Mədaxil", amount)
        return self.balance

    def withdraw(self, amount):
        amount = self._check_amount(amount)
        if amount > self.balance:
            raise BankError("Balansda kifayət qədər vəsait yoxdur.")
        self.balance = round(self.balance - amount, 2)
        self._add_transaction("Məxaric", amount)
        return self.balance

    def history(self):
        return list(self.transactions)

    def _check_amount(self, amount):
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            raise BankError("Məbləğ rəqəm olmalıdır.")
        if amount <= 0:
            raise BankError("Məbləğ sıfırdan böyük olmalıdır.")
        return round(amount, 2)

    def _add_transaction(self, kind, amount):
        self.transactions.append({
            "tarix": datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
            "nov": kind,
            "mebleg": amount,
            "balans": self.balance,
        })

    def __str__(self):
        return f"{self.account_number} | {self.owner} | Balans: {self.balance:.2f} AZN"


class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = {}
        self._next_number = 1001

    def open_account(self, owner, balance=0.0):
        number = str(self._next_number)
        self._next_number += 1
        account = Account(owner, number, balance)
        self.accounts[number] = account
        return account

    def get_account(self, number):
        account = self.accounts.get(str(number))
        if account is None:
            raise BankError("Hesab tapılmadı.")
        return account

    def deposit(self, number, amount):
        return self.get_account(number).deposit(amount)

    def withdraw(self, number, amount):
        return self.get_account(number).withdraw(amount)
