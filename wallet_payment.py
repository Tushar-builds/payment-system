from payment import Payment

class WalletPayment(Payment):

    def __init__(self, wallet_id, balance, amount, payment_id):
        super().__init__(amount, payment_id)
        self.wallet_id = wallet_id
        self.balance = balance

    def check_balance(self):
        return self.balance >= self.amount

    def deduct_balance(self):
        self.balance -= self.amount

    def pay(self):
        if self.check_balance():
            self.deduct_balance()
            self.status = "Success"
            print("Payment successful using Wallet")
        else:
            self.status = "Failed"
            print("Insufficient wallet balance")