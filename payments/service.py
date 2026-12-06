
from payments.models import PaymentIntent


class PaymentService:
    def __init__(self):
        self.payments = {}

    def create_payment(self, payment_id, amount_minor, currency):
        if payment_id in self.payments:
            raise ValueError("Duplicate payment ID")

        payment = PaymentIntent(
            payment_id,
            amount_minor,
            currency
        )

        self.payments[payment_id] = payment
        return payment

    def get_payment(self, payment_id):
        return self.payments.get(payment_id)

    def authorize(self, payment_id):
        payment = self._require_payment(payment_id)
        payment.authorize()
        return payment

    def capture(self, payment_id):
        payment = self._require_payment(payment_id)
        payment.capture()
        return payment

    def cancel(self, payment_id):
        payment = self._require_payment(payment_id)
        payment.cancel()
        return payment

    def refund(self, payment_id):
        payment = self._require_payment(payment_id)
        payment.refund()
        return payment

    def get_transaction_history(self, payment_id):
        payment = self._require_payment(payment_id)
        return list(payment.history)

    def _require_payment(self, payment_id):
        payment = self.get_payment(payment_id)

        if payment is None:
            raise KeyError("Payment not found")

        return payment
