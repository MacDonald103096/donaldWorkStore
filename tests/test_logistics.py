import unittest

from logistics.shipment import Shipment
from logistics.assignment import assign_courier


class LogisticsTests(unittest.TestCase):
    def test_shipment_lifecycle(self):
        shipment = Shipment("TRACK-1", "Bucharest")

        shipment.transition_to("collected")
        shipment.transition_to("in_transit")
        shipment.transition_to("out_for_delivery")
        shipment.transition_to("delivered")

        self.assertEqual(shipment.status, "delivered")
        self.assertEqual(len(shipment.events), 5)

    def test_courier_assignment(self):
        couriers = [
            {
                "id": "A",
                "available": True,
                "active_deliveries": 4
            },
            {
                "id": "B",
                "available": True,
                "active_deliveries": 1
            }
        ]

        result = assign_courier(None, couriers)

        self.assertEqual(result["id"], "B")


if __name__ == "__main__":
    unittest.main()
