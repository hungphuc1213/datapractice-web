# Expected verdict: WA
# Bug: compares 'DD/MM/YYYY' strings: '03/03/2026' < '28/02/2026' as text
# Bug (vi): so sánh chuỗi 'DD/MM/YYYY': '03/03/2026' < '28/02/2026' theo thứ tự chữ
def late_shipments(shipments):
    return [s["parcel"] for s in shipments if s["delivered"] > s["promised"]]
