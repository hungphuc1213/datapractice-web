# Expected verdict: WA
# Bug: top_city without cleaning the city text
# Bug (vi): top_city mà không làm sạch tên thành phố
def dashboard(orders):
    done = [o for o in orders if o["status"].strip().lower() == "completed"]
    revenue = sum(o["qty"] * o["price"] for o in done)
    city, product = {}, {}
    for o in done:
        city[o["city"]] = city.get(o["city"], 0) + o["qty"] * o["price"]
        product[o["product"]] = product.get(o["product"], 0) + o["qty"] * o["price"]
    returned = sum(1 for o in orders if o["status"].strip().lower() == "returned")
    best = lambda d: sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
    return {"revenue": revenue, "orders": len(done), "aov": round(revenue / len(done)), "top_city": best(city),
            "top_product": best(product), "return_rate": round(returned / len(orders), 3)}
