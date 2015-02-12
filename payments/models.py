class PaymentIntent:
    def __init__(self, payment_id, amount_minor, currency):
        if not payment_id:
            raise ValueError("payment_id is required")

        if amount_minor <= 0:
            raise ValueError("amount_minor must be positive")

        if not currency or len(currency) != 3:
            raise ValueError("currency must have three letters")

        self.payment_id = payment_id
        self.amount_minor = int(amount_minor)
        self.currency = currency.upper()
        self.status = "created"

    def authorize(self):
        if self.status != "created":
            raise ValueError("Invalid authorization transition")

        self.status = "authorized"

    def capture(self):
        if self.status != "authorized":
            raise ValueError("Invalid capture transition")

        self.status = "captured"
