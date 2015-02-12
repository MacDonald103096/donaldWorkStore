def assign_courier(shipment, couriers):
    if not couriers:
        raise ValueError("At least one courier is required")

    available = [
        courier for courier in couriers
        if courier.get("available", False)
    ]

    if not available:
        return None

    available.sort(
        key=lambda courier: courier.get("active_deliveries", 0)
    )

    return available[0]
