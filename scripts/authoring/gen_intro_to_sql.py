"""Generate visible / hidden_1 / hidden_2 datasets for the intro-to-sql topic (sql-101..sql-110).

Usage:
    python scripts/authoring/gen_intro_to_sql.py [--root problems]

Domain: the product catalog of "PawPantry", a fictional online pet-supplies shop.
Tables:
    products  (product_id, product_name, brand, pet_type, category, price, weight_g, rating,
               stock_qty, launch_year, origin_city, discount_code)
    suppliers (supplier_id, supplier_name, city, region, founded_year, employees)

- visible  : small hand-crafted catalog shown to learners (shared by all product problems).
- hidden_1 : hand-crafted edge cases (NULL rating/stock/city/discount, 'Cat ' vs 'Catnip',
             mixed case names, BETWEEN boundary years, ties at the top-N boundary...).
- hidden_2 : larger random catalog (fixed seed) + problem-specific trap rows.

All brands, products, suppliers and numbers are invented. Prices are USD with 2 decimals.
Output is deterministic, so re-running produces identical CSVs. NULL is written as an empty field.
"""
from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path

TOPIC = "intro-to-sql"
N = None  # NULL marker

COLUMNS = {
    "products": ["product_id", "product_name", "brand", "pet_type", "category", "price", "weight_g",
                 "rating", "stock_qty", "launch_year", "origin_city", "discount_code"],
    "suppliers": ["supplier_id", "supplier_name", "city", "region", "founded_year", "employees"],
}

PROBLEM_TABLES = {
    "sql-101-product-list-aliases": ["products"],
    "sql-102-unique-pet-category-pairs": ["products"],
    "sql-103-catalog-variety-counts": ["products"],
    "sql-104-large-suppliers-outside-coastal": ["suppliers"],
    "sql-105-bird-and-fish-launches-2018-2022": ["products"],
    "sql-106-newsletter-eligible-products": ["products"],
    "sql-107-names-starting-with-cat": ["products"],
    "sql-108-missing-rating-or-stock": ["products"],
    "sql-109-merchandiser-catalog-view": ["products"],
    "sql-110-top5-rated-dog-products": ["products"],
}

# ---------------------------------------------------------------------------
# products: visible (shared)
# (id, name, brand, pet_type, category, price, weight_g, rating, stock_qty, launch_year,
#  origin_city, discount_code)
# ---------------------------------------------------------------------------
PRODUCTS_VISIBLE = [
    (1, "Cat Tree Tower", "Whisker & Co", "Cat", "Habitat", "89.99", 12500, "4.6", 14, 2021, "Porto", "SPRING10"),
    (2, "Catnip Mice Trio", "Whisker & Co", "Cat", "Toys", "6.49", 60, "4.8", 120, 2019, "Lyon", N),
    (3, "Dog Dental Chews", "Hearthound", "Dog", "Treats", "12.99", 340, "4.4", N, 2022, "Denver", N),
    (4, "CAT WATER FOUNTAIN", "Whisker Works", "Cat", "Health", "34.50", 1800, N, 22, 2023, "Osaka", "CLEAR90"),
    (5, "cat grooming glove", "Whisker Works", "Cat", "Grooming", "9.99", 120, "4.1", 0, 2020, N, "STAFF50"),
    (6, "Parakeet Seed Mix", "Fin & Feather", "Bird", "Food", "7.25", 1000, "4.5", 80, 2018, "Valencia", N),
    (7, "Aquarium Gravel Blend", "Fin & Feather", "Fish", "Habitat", "15.00", 5000, "3.9", 40, 2023, "Vancouver", "SPRING10"),
    (8, "Hamster Hideaway Hut", "Nibble Nook", "Small Pet", "Habitat", "18.75", 450, "4.7", N, 2021, N, N),
    (9, "Kitty Cat Scratcher", "Whisker & Co", "Cat", "Toys", "21.00", 900, "4.6", 35, 2024, "Porto", "WELCOME5"),
    (10, "Catalina Ceramic Bowl", "Hearthound", "Dog", "Accessories", "24.00", 700, "4.4", 16, 2022, "Osaka", N),
    (11, "Cat Litter Starter Bundle", "Whisker Works", "Cat", "Habitat", "42.00", 9000, "4.3", 10, 2022, "Lyon", N),
    (12, "Dog Rope Tug", "Tailwind", "Dog", "Toys", "8.99", 250, "4.6", N, 2019, "Austin", N),
    (13, "Goldfish Flakes", "Fin & Feather", "Fish", "Food", "4.50", 50, N, N, 2022, "Osaka", "CLEAR90"),
    (14, "Canary Swing Perch", "Fin & Feather", "Bird", "Toys", "11.20", 150, "4.2", 18, 2017, "Valencia", "STAFF50"),
    (15, "Rabbit Hay Bales", "Furrow Farms", "Small Pet", "Food", "13.40", 2000, "4.6", 55, 2023, "Denver", N),
    (16, "Dog Orthopedic Bed", "Hearthound", "Dog", "Habitat", "129.00", 4200, "4.9", 6, 2024, "Austin", N),
    (17, "Puppy Training Treats", "Tailwind", "Dog", "Treats", "9.99", 200, "4.6", 90, 2020, N, "SPRING10"),
    (18, "Betta Leaf Hammock", "Fin & Feather", "Fish", "Habitat", "5.75", 30, "4.0", 25, 2021, "Vancouver", N),
    (19, "Dog Salmon Jerky", "Tailwind", "Dog", "Treats", "14.25", 300, "4.6", 0, 2023, "Denver", N),
    (20, "Dog Cooling Mat", "Hearthound", "Dog", "Habitat", "39.00", 1500, N, 12, 2021, "Austin", "CLEAR90"),
    (21, "Dog Paw Balm", "Tailwind", "Dog", "Grooming", "11.50", 60, "4.4", 30, 2021, "Denver", N),
]

# ---------------------------------------------------------------------------
# products: hidden_1 (hand-crafted edge cases, shared)
# ---------------------------------------------------------------------------
PRODUCTS_HIDDEN_1 = [
    (201, "CAT BED DELUXE", "Velvet Paw", "Cat", "Habitat", "54.00", 2300, "4.7", 8, 2022, "Bremen", N),
    (202, "cat collar with bell", "Velvet Paw", "Cat", "Accessories", "7.80", 40, N, N, 2021, N, "STAFF50"),
    (203, "Catapult Ball Launcher", "Tailwind", "Dog", "Toys", "64.90", 1900, "4.8", 5, 2020, "Austin", N),
    (204, "Cats Cradle Teaser", "Whisker & Co", "Cat", "Toys", "5.10", 35, "4.2", 70, 2019, "Lyon", "CLEAR90"),
    (205, "Cat-Proof Cable Guard", "Whisker Works", "Cat", "Accessories", "12.00", 300, "3.8", 44, 2023, "Osaka", N),
    (206, "Cat Toy Mega bundle", "Whisker & Co", "Cat", "Toys", "19.99", 600, "4.5", 15, 2021, "Lyon", N),
    (207, "Big Cat Climber", "Velvet Paw", "Cat", "Habitat", "149.00", 21000, "4.9", 3, 2024, "Bremen", N),
    (208, "Cat Dental Treats", "Nibble Nook", "Cat", "Treats", "6.25", 90, "4.4", N, 2020, "Tampere", "SPRING10"),
    (209, "Cockatiel Pellets", "Fin & Feather", "Bird", "Food", "9.40", 1200, "4.3", 60, 2022, "Valencia", N),
    (210, "Finch Nest Pouch", "Fin & Feather", "Bird", "Habitat", "6.60", 80, N, 20, 2023, "Valencia", "STAFF50"),
    (211, "Koi Pond Pellets", "Fin & Feather", "Fish", "Food", "22.00", 3000, "4.1", N, 2018, "Osaka", N),
    (212, "Fish Tank Heater", "Coral Cove", "Fish", "Health", "28.50", 400, "4.6", 12, 2016, "Tampere", "CLEAR90"),
    (213, "Shrimp Moss Ball", "Coral Cove", "Fish", "Habitat", "3.20", 20, "4.0", 200, 2020, N, N),
    (214, "Guinea Pig Fleece Liner", "Nibble Nook", "Small Pet", "Habitat", "16.00", 500, "4.5", 0, 2022, "Bremen", "CLEAR90"),
    (215, "Chinchilla Dust Bath", "Furrow Farms", "Small Pet", "Grooming", "10.50", 1500, N, 9, 2019, "Denver", "WELCOME5"),
    (216, "Dog Puzzle Feeder", "Tailwind", "Dog", "Toys", "18.00", 800, "4.8", 25, 2019, "Austin", N),
    (217, "Dog Winter Jacket", "Hearthound", "Dog", "Accessories", "45.00", 350, "4.8", 11, 2023, "Tampere", "SPRING10"),
    (218, "Dog Lick Mat", "Tailwind", "Dog", "Toys", "18.00", 200, "4.8", 40, 2021, "Austin", N),
    (219, "Dog Joint Supplement", "Hearthound", "Dog", "Health", "31.00", 250, N, N, 2022, "Denver", N),
    (220, "Dog Training Clicker", "Tailwind", "Dog", "Accessories", "4.99", 20, "4.7", 150, 2018, "Austin", N),
    (221, "Dog Chew Antler", "Furrow Farms", "Dog", "Treats", "16.40", 180, "4.7", 33, 2023, N, N),
    (222, "Dog Rain Boots", "Hearthound", "Dog", "Accessories", "22.00", 160, "4.7", N, 2020, "Zurich", "CLEAR90"),
    (223, "Dog Snuffle Mat", "Tailwind", "Dog", "Toys", "24.50", 420, "4.9", 7, 2024, "Austin", N),
    (224, "Parrot Rope Ladder", "Fin & Feather", "Bird", "Toys", "13.00", 260, "4.4", N, 2021, "Zurich", N),
    (225, "Hamster Wheel Silent", "Nibble Nook", "Small Pet", "Toys", "19.20", 700, "4.6", 14, 2021, "Zurich", N),
]

# ---------------------------------------------------------------------------
# products: hidden_2 (random catalog, fixed seed)
# ---------------------------------------------------------------------------
PET_ITEMS = {
    "Dog": ["Chew Bone", "Leash", "Harness", "Kibble", "Squeaky Duck", "Crate Pad", "Shampoo", "Biscuits"],
    "Cat": ["Scratch Post", "Laser Toy", "Kibble", "Litter Scoop", "Feather Wand", "Hammock", "Brush"],
    "Bird": ["Seed Bell", "Cuttlebone", "Mirror Toy", "Perch Set", "Bath Dish"],
    "Fish": ["Flake Food", "Water Conditioner", "Air Stone", "Net", "Algae Wafers"],
    "Small Pet": ["Hay Cubes", "Chew Sticks", "Tunnel", "Bedding", "Water Bottle"],
}
PET_WORD = {"Dog": "Dog", "Cat": "Cat", "Bird": "Bird", "Fish": "Aquarium", "Small Pet": "Hamster"}
ADJ = ["Cozy", "Classic", "Premium", "Mini", "Jumbo", "Eco", "Turbo", "Gentle", "Rustic", "Bright"]
CATEGORIES = ["Food", "Treats", "Toys", "Grooming", "Habitat", "Health", "Accessories"]
BRANDS = ["Tailwind", "Hearthound", "Whisker & Co", "Whisker Works", "Fin & Feather", "Nibble Nook",
          "Furrow Farms", "Velvet Paw", "Coral Cove"]
CITIES = ["Austin", "Bremen", "Denver", "Lyon", "Osaka", "Porto", "Tampere", "Valencia", "Vancouver",
          "Zurich", "Krakow"]
CODES = ["CLEAR90", "STAFF50", "SPRING10", "WELCOME5"]


def random_products(seed: int, n: int, start_id: int) -> list[tuple]:
    rng = random.Random(seed)
    rows, seen = [], set()
    pid = start_id
    pets = ["Dog", "Dog", "Cat", "Cat", "Bird", "Fish", "Small Pet"]
    while len(rows) < n:
        pet = rng.choice(pets)
        item = f"{rng.choice(ADJ)} {rng.choice(PET_ITEMS[pet])}"
        word = PET_WORD[pet]
        if pet == "Cat":
            r = rng.random()
            if r < 0.35:
                word = "Cat"
            elif r < 0.45:
                word = "CAT"
                item = item.upper()
            elif r < 0.55:
                word = "cat"
                item = item.lower()
            elif r < 0.70:
                word = rng.choice(["Catnip", "Cats", "Catalina", "Kitty Cat", "Cat-Safe"])
            else:
                word = "Kitten"
        name = f"{word} {item}"
        if rng.random() < 0.08:
            name += rng.choice([" Bundle", " bundle", " BUNDLE"])
        if name in seen:
            continue
        seen.add(name)
        price = f"{rng.randint(3, 160)}.{rng.choice(['00', '49', '99', '25', '75'])}"
        weight = rng.randint(2, 400) * 10
        rating = N if rng.random() < 0.15 else f"{rng.randint(30, 50) / 10:.1f}"
        stock = N if rng.random() < 0.15 else rng.choice([0, rng.randint(1, 250)])
        year = rng.randint(2015, 2025)
        city = N if rng.random() < 0.15 else rng.choice(CITIES)
        code = N if rng.random() < 0.55 else rng.choice(CODES)
        rows.append((pid, name, rng.choice(BRANDS), pet, rng.choice(CATEGORIES), price, weight, rating,
                     stock, year, city, code))
        pid += 1
    return rows


PRODUCTS_HIDDEN_2 = random_products(seed=2026, n=80, start_id=1001)

# Problem-specific extra rows (appended to the shared catalog of that test)
PRODUCTS_EXTRA = {
    "sql-102-unique-pet-category-pairs": {
        "hidden_2": [
            (1901, "Gecko Heat Lamp", "Coral Cove", "Small Pet", "Health", "29.00", 300, "4.1", 5, 2022, "Krakow", N),
            (1902, "Gecko Heat Lamp XL", "Coral Cove", "Small Pet", "Health", "35.00", 450, "4.2", 4, 2022, "Krakow", N),
        ],
    },
    "sql-105-bird-and-fish-launches-2018-2022": {
        "hidden_2": [
            (1901, "Lovebird Millet Spray", "Fin & Feather", "Bird", "Treats", "3.75", 100, "4.5", 50, 2018, "Porto", N),
            (1902, "Guppy Breeding Box", "Coral Cove", "Fish", "Habitat", "8.20", 150, "4.0", 22, 2022, "Osaka", N),
            (1903, "Budgie Bath House", "Fin & Feather", "Bird", "Habitat", "12.40", 400, "4.1", 9, 2023, "Porto", N),
            (1904, "Tetra Color Granules", "Coral Cove", "Fish", "Food", "6.10", 90, "3.9", 31, 2017, "Osaka", N),
        ],
    },
    "sql-106-newsletter-eligible-products": {
        "hidden_2": [
            (1901, "Rat Climbing Rope", "Nibble Nook", "Small Pet", "Toys", "7.00", 120, "4.2", 12, 2021, "Bremen", N),
            (1902, "Kitten Milk Formula", "Velvet Paw", "Cat", "Food", "15.00", 400, "4.6", 30, 2022, "Bremen", "CLEAR90"),
            (1903, "Macaw Foraging Box", "Fin & Feather", "Bird", "Toys", "18.00", 500, "4.4", 6, 2023, "Porto", "STAFF50"),
        ],
    },
    "sql-107-names-starting-with-cat": {
        "hidden_2": [
            (1901, "CAT TUNNEL", "Velvet Paw", "Cat", "Toys", "17.00", 700, "4.3", 20, 2021, "Lyon", N),
            (1902, "Catamaran Fish Feeder", "Coral Cove", "Fish", "Accessories", "9.00", 200, "4.0", 15, 2022, "Osaka", N),
            (1903, "cat window perch BUNDLE", "Velvet Paw", "Cat", "Habitat", "38.00", 1500, "4.5", 7, 2023, "Lyon", N),
            (1904, "Cat", "Velvet Paw", "Cat", "Toys", "1.00", 10, N, N, 2020, N, N),
        ],
    },
    "sql-108-missing-rating-or-stock": {
        "hidden_2": [
            (1901, "Ferret Hammock", "Nibble Nook", "Small Pet", "Habitat", "14.00", 350, N, N, 2020, "Krakow", N),
            (1902, "Ferret Shampoo", "Nibble Nook", "Small Pet", "Grooming", "8.00", 250, N, 18, 2021, "Krakow", N),
            (1903, "Ferret Tube", "Nibble Nook", "Small Pet", "Toys", "11.00", 600, "4.0", N, 2016, "Krakow", N),
        ],
    },
    "sql-109-merchandiser-catalog-view": {
        "hidden_2": [
            (1901, "Tortoise Basking Rock", "Coral Cove", "Small Pet", "Habitat", "27.00", 2500, N, N, 2023, N, N),
            (1902, "Tortoise Calcium Dust", "Coral Cove", "Small Pet", "Health", "9.00", 100, "4.2", 40, 2024, N, N),
            (1903, "Axolotl Cave", "Coral Cove", "Fish", "Habitat", "16.00", 900, N, 3, 2022, "Zurich", N),
        ],
    },
    "sql-110-top5-rated-dog-products": {
        "hidden_2": [
            (1901, "Dog Agility Hoop", "Tailwind", "Dog", "Toys", "33.00", 1200, "5.0", 10, 2019, "Austin", N),
            (1902, "Dog Calming Vest", "Hearthound", "Dog", "Health", "33.00", 400, "5.0", 8, 2023, "Denver", N),
            (1903, "Dog Mystery Box", "Tailwind", "Dog", "Toys", "25.00", 900, N, 20, 2021, "Austin", N),
            (1904, "Dog Smart Collar", "Hearthound", "Dog", "Accessories", "99.00", 80, "5.0", 15, 2024, "Denver", N),
            (1905, "Dog Treat Pouch", "Tailwind", "Dog", "Accessories", "6.00", 70, "5.0", 60, 2020, "Austin", N),
        ],
    },
}

# ---------------------------------------------------------------------------
# suppliers
# (supplier_id, supplier_name, city, region, founded_year, employees)
# ---------------------------------------------------------------------------
SUPPLIERS_VISIBLE = [
    (1, "Barkwell Foods", "Denver", "Central", 1998, 420),
    (2, "Seabright Aquatics", "Vancouver", "Coastal", 2005, 310),
    (3, "Meadowline Hay Co", "Boise", "North", 2011, 85),
    (4, "Purrfect Plastics", "Tulsa", "South", 2009, 200),
    (5, "Harbor Pet Goods", "Portland", "Coastal", 1987, 650),
    (6, "Ridgeway Kennels Supply", "Omaha", "Central", 2014, 230),
    (7, "Sunfield Seeds", "Fresno", "West", 2001, 150),
    (8, "Northpine Grooming", "Duluth", "North", 1995, 1200),
    (9, "Tidepool Nets", "Galveston", "Coastal", 2018, 40),
    (10, "Cinder Ceramics", "Mesa", "South", 2020, N),
    (11, "Oakhollow Toys", "Reno", "West", 2008, 201),
]

SUPPLIERS_HIDDEN_1 = [
    (101, "Granite Feed Mill", "Cheyenne", "North", 1979, 200),       # exactly 200 -> excluded
    (102, "Bluefin Supply", "Mobile", "Coastal", 1990, 5000),          # big but Coastal
    (103, "Willowbark Treats", "Wichita", "Central", 2016, 201),       # just above
    (104, "Quarry Litter Works", "Provo", "West", 2003, N),            # unknown size
    (105, "Pebble Lane Aquaria", "Savannah", "Coastal", 2012, 199),
    (106, "Foxglove Fabrics", "Lubbock", "South", 2007, 880),
    (107, "Stonebrook Bowls", "Fargo", "North", 2019, 12),
    (108, "Larkspur Avian", "Tucson", "West", 1999, 260),
    (109, "Redfern Biscuits", "Topeka", "Central", 2010, 199),
    (110, "Saltmarsh Kelp", "Biloxi", "Coastal", 2021, 201),
]


def random_suppliers(seed: int, n: int, start_id: int) -> list[tuple]:
    rng = random.Random(seed)
    first = ["Amber", "Birch", "Copper", "Dune", "Elm", "Fern", "Glen", "Hazel", "Iron", "Juniper",
             "Kestrel", "Linden", "Maple", "Nettle", "Orchard", "Pine", "Quill", "Rowan", "Sable", "Thistle"]
    second = ["Pet Supply", "Feeds", "Aquatics", "Toyworks", "Grooming", "Habitats", "Treat Co", "Wholesale"]
    cities = ["Akron", "Boulder", "Casper", "Dayton", "Eugene", "Flint", "Helena", "Joplin", "Laredo",
              "Macon", "Ogden", "Pueblo", "Salem", "Yuma"]
    regions = ["North", "South", "Central", "Coastal", "West"]
    rows, seen = [], set()
    sid = start_id
    while len(rows) < n:
        name = f"{rng.choice(first)} {rng.choice(second)}"
        if name in seen:
            continue
        seen.add(name)
        r = rng.random()
        if r < 0.10:
            emp = N
        elif r < 0.22:
            emp = 200
        else:
            emp = rng.randint(5, 900) + rng.choice([0, 0, 1, -1])
        rows.append((sid, name, rng.choice(cities), rng.choice(regions), rng.randint(1970, 2024), emp))
        sid += 1
    return rows


SUPPLIERS_HIDDEN_2 = random_suppliers(seed=104, n=45, start_id=1001)

BASE = {
    "products": {"visible": PRODUCTS_VISIBLE, "hidden_1": PRODUCTS_HIDDEN_1, "hidden_2": PRODUCTS_HIDDEN_2},
    "suppliers": {"visible": SUPPLIERS_VISIBLE, "hidden_1": SUPPLIERS_HIDDEN_1, "hidden_2": SUPPLIERS_HIDDEN_2},
}


def write_csv(path: Path, columns: list[str], rows: list[tuple]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columns)
        for row in rows:
            assert len(row) == len(columns), (path, row)
            w.writerow(["" if v is None else v for v in row])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="problems")
    args = ap.parse_args()
    topic_dir = Path(args.root) / TOPIC
    for slug, tables in PROBLEM_TABLES.items():
        for test_id in ("visible", "hidden_1", "hidden_2"):
            for table in tables:
                rows = list(BASE[table][test_id])
                if table == "products":
                    rows += PRODUCTS_EXTRA.get(slug, {}).get(test_id, [])
                ids = [r[0] for r in rows]
                assert len(ids) == len(set(ids)), (slug, test_id, table)
                write_csv(topic_dir / slug / "data" / test_id / f"{table}.csv", COLUMNS[table], rows)
    print(f"wrote datasets for {len(PROBLEM_TABLES)} problems under {topic_dir}")


if __name__ == "__main__":
    main()
