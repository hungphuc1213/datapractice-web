def late_shipments(shipments):
    return [s["parcel"] for s in shipments if s["delivered"] > s["promised"]]
