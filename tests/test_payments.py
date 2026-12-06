import unittest

from payments.service import PaymentService


class PaymentTests(unittest.TestCase):

    def test_create_payment(self):
        service = PaymentService()
        payment = service.create_payment("demo-1", 1000, "USD")
        self.assertEqual(payment.status, "created")

    def test_authorize_payment(self):
        service = PaymentService()
        service.create_payment("demo-2", 1000, "USD")
        payment = service.authorize("demo-2")
        self.assertEqual(payment.status, "authorized")

    def test_payment_cancellation(self):
        service = PaymentService()
        service.create_payment("demo-3", 1000, "USD")
        payment = service.cancel("demo-3")
        self.assertEqual(payment.status, "cancelled")

    def test_payment_refund(self):
        service = PaymentService()
        service.create_payment("demo-4", 2000, "EUR")
        service.authorize("demo-4")
        service.capture("demo-4")
        payment = service.refund("demo-4")
        self.assertEqual(payment.status, "refunded")

        history = service.get_transaction_history("demo-4")
        self.assertEqual(len(history), 4)


if __name__ == "__main__":
    unittest.main()
