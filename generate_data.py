import csv
import os
import random
from datetime import datetime, timedelta

random.seed(42)

data_dir = os.path.join(os.getcwd(), "data")
os.makedirs(data_dir, exist_ok=True)

first_names = [
    "Ava", "Liam", "Noah", "Emma", "Olivia", "Sophia", "Mason", "Isabella",
    "Logan", "Mia", "Ethan", "Harper", "Lucas", "Evelyn", "Henry", "Abigail",
    "James", "Amelia", "Benjamin", "Charlotte"
]
last_names = [
    "Johnson", "Smith", "Williams", "Brown", "Jones", "Garcia", "Miller",
    "Davis", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
    "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee"
]
cities = [
    ("New York", "USA"), ("Los Angeles", "USA"), ("London", "UK"),
    ("Berlin", "Germany"), ("Paris", "France"), ("Madrid", "Spain"),
    ("Sydney", "Australia"), ("Toronto", "Canada"), ("Tokyo", "Japan"),
    ("Singapore", "Singapore"), ("Chicago", "USA"), ("Houston", "USA"),
    ("Seattle", "USA"), ("Melbourne", "Australia"), ("Munich", "Germany"),
    ("Dublin", "Ireland"), ("Zurich", "Switzerland"), ("Stockholm", "Sweden"),
    ("Lisbon", "Portugal"), ("Dubai", "UAE")
]

def slugify(name):
    return name.lower().replace(" ", ".")

customers = []
for cid in range(1, 51):
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    city, country = random.choice(cities)
    email = f"{slugify(name)}{cid}@example.com"
    customers.append({
        "id": cid,
        "name": name,
        "email": email,
        "city": city,
        "country": country,
    })

category_data = [
    (1, "Electronics", "Devices and accessories"),
    (2, "Home & Kitchen", "Furniture, decor, and appliances"),
    (3, "Fashion", "Clothing, shoes, and accessories"),
    (4, "Sports", "Fitness and outdoor gear"),
    (5, "Beauty", "Cosmetics and personal care")
]

products = []
product_names = [
    "Wireless Headphones", "Smartphone", "Laptop Sleeve", "Bluetooth Speaker",
    "4K Monitor", "Gaming Mouse", "Mechanical Keyboard", "USB-C Hub",
    "Electric Kettle", "Air Fryer", "Espresso Machine", "Vacuum Cleaner",
    "Desk Lamp", "Throw Blanket", "Ceramic Vase", "Cookware Set",
    "Running Shoes", "Yoga Mat", "Fitness Tracker", "Hiking Backpack",
    "Graphic T-Shirt", "Denim Jacket", "Leather Wallet", "Sunglasses",
    "Moisturizing Cream", "Facial Serum", "Hair Dryer", "Body Lotion",
    "Perfume", "Lipstick", "Camping Tent", "Sleeping Bag", "Action Camera",
    "Smart Watch", "Tablet", "Portable Charger", "Noise-Cancel Earbuds",
    "Router", "LED Strip Lights", "Portable SSD", "Photo Printer",
    "Office Chair", "Standing Desk", "Bookshelf", "Area Rug",
    "Winter Coat", "Casual Sneakers", "Travel Duffel", "Wireless Charger",
    "Hydration Pack", "Cycling Helmet", "Resistance Bands", "Foam Roller",
    "BBQ Grill", "Cutlery Set", "Food Processor", "Slow Cooker",
    "Silk Scarf", "Leather Belt", "Stud Earrings", "Beanie Hat",
    "Aftershave", "Nail Polish", "Shampoo", "Conditioner",
    "Gaming Console", "VR Headset", "Drone", "Smart Thermostat",
    "Desk Organizer", "Wall Art Print", "Floor Lamp", "Planter Set",
    "Weekender Bag", "Travel Pillow", "Carry-On Suitcase", "Toiletry Kit",
    "Cycling Jersey", "Trekking Poles", "Golf Glove", "Basketball",
    "Face Mask Pack", "Eye Cream", "Sunscreen", "Body Wash",
    "Graphic Hoodie", "Polo Shirt", "Chino Pants", "Athletic Shorts",
    "Studio Microphone", "Webcam", "Tripod", "Ring Light",
    "Smart Scale", "Water Bottle", "Blender", "Juicer"
]

category_ids = [c[0] for c in category_data]
for pid in range(1, 101):
    name = product_names[(pid - 1) % len(product_names)] + f" {pid}"
    products.append({
        "id": pid,
        "name": name,
        "category_id": random.choice(category_ids),
        "price": round(random.uniform(5, 500), 2),
        "stock": random.randint(0, 500)
    })

orders = []
order_items = []
statuses = ["pending", "processing", "shipped", "delivered", "cancelled"]
start_date = datetime.now() - timedelta(days=365)

product_lookup = {p["id"]: p for p in products}

order_item_id = 1
for oid in range(1, 201):
    customer_id = random.choice(customers)["id"]
    order_date = start_date + timedelta(days=random.randint(0, 365), hours=random.randint(0, 23))
    status = random.choice(statuses)
    orders.append({
        "id": oid,
        "customer_id": customer_id,
        "order_date": order_date,
        "total_amount": 0.0,
        "status": status
    })

    chosen_products = random.sample(products, 2)
    order_total = 0.0
    for prod in chosen_products:
        quantity = random.randint(1, 5)
        base_price = prod["price"]
        price = round(base_price * random.uniform(0.9, 1.1), 2)
        order_total += price * quantity
        order_items.append({
            "id": order_item_id,
            "order_id": oid,
            "product_id": prod["id"],
            "quantity": quantity,
            "price": price
        })
        order_item_id += 1

    orders[-1]["total_amount"] = round(order_total, 2)

# Ensure we only have 400 order items (2 per order)
assert len(order_items) == 400

# Write CSV files
with open(os.path.join(data_dir, "customers.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "email", "city", "country"])
    writer.writeheader()
    writer.writerows(customers)

with open(os.path.join(data_dir, "categories.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "description"])
    writer.writeheader()
    for row in category_data:
        writer.writerow({"id": row[0], "name": row[1], "description": row[2]})

with open(os.path.join(data_dir, "products.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "category_id", "price", "stock"])
    writer.writeheader()
    writer.writerows(products)

with open(os.path.join(data_dir, "orders.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "customer_id", "order_date", "total_amount", "status"])
    writer.writeheader()
    for order in orders:
        writer.writerow({
            "id": order["id"],
            "customer_id": order["customer_id"],
            "order_date": order["order_date"].strftime("%Y-%m-%d %H:%M:%S"),
            "total_amount": f"{order['total_amount']:.2f}",
            "status": order["status"]
        })

with open(os.path.join(data_dir, "order_items.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "order_id", "product_id", "quantity", "price"])
    writer.writeheader()
    writer.writerows(order_items)
