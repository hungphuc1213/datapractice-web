# Expected verdict: WA
# Bug: compares status == 'completed' without cleaning: 'Completed ' is missed
# Bug (vi): so sánh status == 'completed' mà không làm sạch: bỏ sót 'Completed '
def completed_revenue(orders):
    return sum(o["qty"] * o["price"] for o in orders if o["status"] == "completed")
