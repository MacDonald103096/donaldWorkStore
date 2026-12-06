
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

        self.history = [
            {"status": "created"}
        ]

    def _change_status(self, new_status, allowed_statuses):
        if self.status not in allowed_statuses:
            raise ValueError(
                f"Cannot change payment from {self.status} to {new_status}"
            )

        self.status = new_status
        self.history.append({"status": new_status})

    def authorize(self):
        self._change_status("authorized", ["created"])

    def capture(self):
        self._change_status("captured", ["authorized"])

    def cancel(self):
        self._change_status(
            "cancelled",
            ["created", "authorized"]
        )

    def refund(self):
        self._change_status("refunded", ["captured"])
