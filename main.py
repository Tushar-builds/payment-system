from upi_payment import UPIPayment
from card_payment import CardPayment
from wallet_payment import WalletPayment


def main():

    # UPI Payment
    upi = UPIPayment("tushar@upi", 500, "P001")
    upi.pay()
    print(upi.generate_receipt())
    print()

    # Card Payment
    card = CardPayment("1234567812345678", 800, "P002")
    card.pay()
    print(card.generate_receipt())
    print()

    # Wallet Payment
    wallet = WalletPayment("W101", 1000, 300, "P003")
    wallet.pay()
    print(wallet.generate_receipt())


if __name__ == "__main__":
    main()