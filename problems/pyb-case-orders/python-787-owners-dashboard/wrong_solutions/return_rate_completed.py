# Expected verdict: WA
# Bug: return_rate divides by completed orders instead of all orders
# Bug (vi): return_rate chia cho số đơn hoàn thành thay vì tổng số đơn
def dashboard(orders):
    done = [o for o in orders if o["status"].strip().lower() == "completed"]
    revenue = sum(o["qty"] * o["price"] for o in done)
    city, product = {}, {}
    for o in done:
        c = o["city"].strip().upper()
        city[c] = city.get(c, 0) + o["qty"] * o["price"]
        product[o["product"]] = product.get(o["product"], 0) + o["qty"] * o["price"]
    returned = sum(1 for o in orders if o["status"].strip().lower() == "returned")
    best = lambda d: sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
    return {"revenue": revenue, "orders": len(done), "aov": round(revenue / len(done)), "top_city": best(city),
            "top_product": best(product), "return_rate": round(returned / len(done), 3)}
