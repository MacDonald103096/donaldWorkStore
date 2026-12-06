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