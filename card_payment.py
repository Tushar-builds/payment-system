from payment import Payment

class CardPayment(Payment):

    def __init__(self, card_number, amount, payment_id):
        super().__init__(amount, payment_id)
        self.card_number = card_number

    def validate_card(self):
        if len(self.card_number) == 16:
            return True
        return False

    def pay(self):
        if self.validate_card():
            self.status = "Success"
            print("Payment successful via card")
        else:
            self.status = "Failed"
            print("Invalid Card Number")