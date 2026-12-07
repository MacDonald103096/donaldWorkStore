import unittest

from payments.service import PaymentService


class PaymentTests(unittest.TestCase):

    def test_payment_lifecycle(self):
        service = PaymentService()
        payment = service.create_payment("demo-1", 1250, "eur")

        self.assertEqual(payment.status, "created")

        service.authorize("demo-1")
        service.capture("demo-1")

        self.assertEqual(payment.status, "captured")

    def test_duplicate_payment(self):
        service = PaymentService()
        service.create_payment("demo-2", 500, "USD")

        with self.assertRaises(ValueError):
            service.create_payment("demo-2", 500, "USD")

    def test_create_payment(self):
        service = PaymentService()
        payment = service.create_payment("demo-3", 1000, "USD")
        self.assertEqual(payment.status, "created")

    def test_authorize_payment(self):
        service = PaymentService()
        payment = service.create_payment("demo-4", 1000, "USD")
        payment = service.authorize("demo-4")
        self.assertEqual(payment.status, "authorized")

    def test_payment_cancellation(self):
        service = PaymentService()
        service.create_payment("demo-5", 1000, "USD")
        payment = service.cancel("demo-5")
        self.assertEqual(payment.status, "cancelled")

    def test_payment_refund(self):
        service = PaymentService()
        service.create_payment("demo-6", 2000, "EUR")
        service.authorize("demo-6")
        service.capture("demo-6")
        payment = service.refund("demo-6")
        self.assertEqual(payment.status, "refunded")


if __name__ == "__main__":
    unittest.main()
