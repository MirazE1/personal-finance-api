class Transaction:
    "Класс для транзакций"

    def __init__(self, type: str, amount: float, category: str):
        self.type = type
        self.amount = amount
        self.category = category

    def __repr__(self):
        return f"<Transaction(type={self.type}, amount=${self.amount}, category={self.category})>"


class Account:
    """Класс для представления банковского счета"""

    def __init__(self, name: str, account_type: str, balance: float = 0):
        self.name = name
        self.account_type = account_type  # "checking", "savings"
        self.balance = balance
        self.transactions = []

    def deposit(self, amount: float) -> None:
        """Положить деньги на счет"""
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self.balance += amount
        print(f"Положили {amount}. Новый баланс: {self.balance}")

    def withdraw(self, amount: float) -> bool:
        """Снять деньги со счета"""
        if amount > self.balance:
            print(f"Недостаточно средств. Баланс: {self.balance}")
            return False

        self.balance -= amount
        print(f"Сняли {amount}. Новый баланс: {self.balance}")
        return True

    def get_balance(self) -> float:
        """Получить баланс счета"""
        return self.balance

    def add_transaction(self, transaction: Transaction):
        self.transactions.append(transaction)
        if transaction.type == "income":
            self.balance += transaction.amount
        elif transaction.type == "expense":
            self.balance -= transaction.amount
        else:
            print("Неверная транзакция. [income/expense]")


class User:
    """Класс для представления пользователя в финансовом приложении"""

    def __init__(self, username: str, email: str, password: str):
        """
        Инициализируем пользователя

        Args:
            username: имя пользователя (например: "john_doe")
            email: электронная почта
            password: пароль
        """
        self.username = username
        self.email = email
        self.password = password  # TODO: нужно хэшировать
        self.accounts = []
        self.transactions = []

    def add_account(self, account: Account) -> None:
        """Добавить счет к пользователю"""
        self.accounts.append(account)

    def get_total_balance(self) -> float:
        """Получить общий баланс по всем счетам"""
        return sum(account.get_balance() for account in self.accounts)

    def is_premium(self) -> bool:
        return self.get_total_balance() > 5000

    def verify_password(self, password: str) -> bool:
        """Проверить пароль"""
        return self.password == password

    def get_info(self) -> str:
        """Получить информацию о пользователе"""
        total_balance = self.get_total_balance()
        return f"User: {self.username}, Email: {self.email}, Total Balance: ${total_balance:.2f}"

    def __repr__(self):
        return f"<User(username={self.username}, accounts={len(self.accounts)})>"
