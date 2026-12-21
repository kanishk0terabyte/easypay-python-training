class shopwallet:
    app_name = "quickpay"
    total_wallets = 0

    def __init__(self, owner, phone, balance=0):
        self.owner = owner
        self._phone = phone
        self.__balance = balance
        shopwallet.total_wallets += 1
    def add_money(self, amount):
        if shopwallet.is_valid_amount(amount):
            self.__balance += amount
            print(f"amount : {amount} added ")
            print(f"current balance : {self.__balance}")
        else:
            print("enter amount greater then zero")
    def pay(self, amount):
        if not shopwallet.is_valid_amount(amount):
            print("invalid amount ,  please enter valid amount")
        elif amount >self.__balance:
            print("insufficient balance")
        else:
            self.__balance -= amount
            print(f"payment amount {amount} successfull")
            print(f"remaining balance {self.__balance}")

    def check_balance(self):
        return self.__balance

    @classmethod
    def change_app_name(cls,new_name):
        cls.app_name=new_name

    @classmethod
    def show_total_wallets(cls):
        print("total wallets created : ",cls.total_wallets)

    @staticmethod

    def is_valid_amount(amount):
        return amount>0
    
if __name__ == "__main__":
    wallets = []
    try:
        n = int(input("How many wallets to create: ").strip())
    except ValueError:
        n = 0

    for i in range(n):
        print(f"\nWallet {i + 1} : ")
        owner = input("Owner name: ").strip()
        phone = input("Phone: ").strip()
        try:
            bal = float(input("Initial balance: ").strip())
        except ValueError:
            bal = 0.0
        wallets.append(shopwallet(owner, phone, bal))

    if wallets:
        w = wallets[0]
        try:
            amt_add = float(input("\nAmount to add in wallet 1 : ").strip())
            w.add_money(amt_add)

            amt_pay = float(input("Amount to pay from wallet 1 : ").strip())
            w.pay(amt_pay)
        except ValueError:
            print("Invalid amount entered")

        w.__balance = 100000
        print("Actual balance : ", w.check_balance())

    new_app = input("\nnew app name (enter to skip) : ").strip()
    if new_app != "":
        shopwallet.change_app_name(new_app)

    print("app name for w2 : ", shopwallet.app_name)
    shopwallet.show_total_wallets()
