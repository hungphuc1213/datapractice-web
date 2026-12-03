# Expected verdict: WA
# Bug: Skips the deduplication step -> re-sent bookings are counted twice
# Bug (vi): Bỏ qua bước loại trùng -> lượt gửi lại bị tính hai lần
import numpy as np
import pandas as pd


def solve(bookings):
    city_map = {"ho chi minh city": "Ho Chi Minh City", "hcmc": "Ho Chi Minh City", "saigon": "Ho Chi Minh City", "ha noi": "Hanoi", "hanoi": "Hanoi", "da nang": "Da Nang", "danang": "Da Nang", "can tho": "Can Tho"}
    df = bookings.copy()
    df["city"] = df["city"].str.strip().str.lower().map(city_map).fillna("Unknown")
    status_map = {"completed": "completed", "complete": "completed", "done": "completed", "cancelled": "cancelled", "canceled": "cancelled", "cancel": "cancelled", "pending": "pending", "new": "pending"}
    df = df[df["status"].str.strip().str.lower().map(status_map) == "completed"]
    price = df["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    df["price_usd"] = pd.to_numeric(price, errors="coerce")
    df = df.dropna(subset=["price_usd"])
    out = df.groupby("city", as_index=False).agg(completed_jobs=("booking_id", "count"), revenue_usd=("price_usd", "sum"))
    out["revenue_usd"] = out["revenue_usd"].round(2)
    return out.sort_values(["revenue_usd", "city"], ascending=[False, True])
