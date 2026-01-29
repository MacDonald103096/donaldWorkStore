class Shipment:
    ALLOWED_TRANSITIONS = {
        "created": ("collected",),
        "collected": ("in_transit",),
        "in_transit": ("out_for_delivery",),
        "out_for_delivery": ("delivered",),
        "delivered": ()
    }

    def __init__(self, tracking_id, destination):
        if not tracking_id or not destination:
            raise ValueError("Tracking ID and destination are required")

        self.tracking_id = tracking_id
        self.destination = destination
        self.status = "created"
        self.events = [{"status": self.status}]

    def transition_to(self, new_status):
        allowed = self.ALLOWED_TRANSITIONS[self.status]

        if new_status not in allowed:
            raise ValueError("Invalid shipment transition")

        self.status = new_status
        self.events.append({"status": new_status})

        return self.status
