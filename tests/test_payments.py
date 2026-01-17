import unittest

from payments.service import PaymentService


class PaymentTests(unittest.TestCase):
    def test_payment_lifecycle(self):
        service = PaymentService()

        payment = service.create_payment(
            "demo-1", 1250, "eur"
        )

        self.assertEqual(payment.status, "created")

        service.authorize("demo-1")
        service.capture("demo-1")

        self.assertEqual(payment.status, "captured")

    def test_duplicate_payment(self):
        service = PaymentService()

        service.create_payment("demo-2", 500, "USD")

        with self.assertRaises(ValueError):
            service.create_payment("demo-2", 500, "USD")


if __name__ == "__main__":
    unittest.main()
