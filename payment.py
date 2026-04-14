class Payment:

    def __init__(self, amount, payment_id):
        self.amount = amount
        self.payment_id = payment_id
        self.status = "Pending"

    def pay(self):
        raise NotImplementedError("Subclasses must implement this method")

    def get_status(self):
        return self.status

    def generate_receipt(self):
        return f"Payment ID: {self.payment_id}, Amount: {self.amount}, Status: {self.status}"