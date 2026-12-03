from datetime import datetime


def late_shipments(shipments):
    fmt = "%d/%m/%Y"
    return [s["parcel"] for s in shipments
            if datetime.strptime(s["delivered"], fmt) > datetime.strptime(s["promised"], fmt)]
