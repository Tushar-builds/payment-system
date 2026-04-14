from payment import Payment

class UPIPayment(Payment):

    def __init__(self, upi_id, amount, payment_id):
        super().__init__(amount, payment_id)
        self.upi_id = upi_id

    def validate_upi(self):
        if "@" in self.upi_id:
            return True
        return False

    def pay(self):
        if self.validate_upi():
            self.status = "Success"
            print("Payment successful via UPI")
        else:
            self.status = "Failed"
            print("Invalid UPI ID")