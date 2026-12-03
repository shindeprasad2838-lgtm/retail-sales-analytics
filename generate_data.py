#!/usr/bin/env python3
"""
Phase 2 — Data Generation
Creates reproducible synthetic retail datasets using Python.

Datasets generated:
- customers: customer_id, name, email, region_id, signup_date
- products: product_id, name, category, price, stock
- orders: order_id, customer_id, order_date, total_amount, status
- order_items: item_id, order_id, product_id, quantity, unit_price
- regions: region_id, region_name, sales_target

Uses fixed random seed for reproducibility.
"""

import os
import random
from datetime import datetime, timedelta

# Ensure reproducibility
RANDOM_SEED = 42
random.seed(RANDOM_SEED)

# Constants
CUSTOMERS_COUNT = 500
PRODUCTS_COUNT = 100
ORDERS_COUNT = 2000
REGIONS_COUNT = 5

# Regions data
REGIONS = [
    {"region_id": 1, "region_name": "North", "sales_target": 500000},
    {"region_id": 2, "region_name": "South", "sales_target": 450000},
    {"region_id": 3, "region_name": "East", "sales_target": 300000},
    {"region_id": 4, "region_name": "West", "sales_target": 400000},
    {"region_id": 5, "region_name": "Central", "sales_target": 350000},
]

# Product categories
PRODUCT_CATEGORIES = [
    "Electronics",
    "Clothing",
    "Home & Garden",
    "Sports & Outdoors",
    "Toys & Games",
    "Food & Beverage",
    "Books",
    "Automotive",
    "Health & Beauty",
    "Office Supplies",
]

# Customer names (for synthetic data)
CUSTOMER_NAMES = [
    "Alice Johnson", "Bob Smith", "Carol Davis", "David Wilson",
    "Emma Brown", "Frank Miller", "Grace Lee", "Henry Taylor",
    "Ivy Martinez", "Jack Anderson", "Kate Thomas", "Leo White",
    "Mia Harris", "Nathan Moore", "Olivia Martin", "Paul Thompson",
    "Quinn Johnson", "Rachel Davis", "Sam Wilson", "Tina Clark",
]

# Email domains
EMAIL_DOMAINS = ["@gmail.com", "@yahoo.com", "@outlook.com", "@company.com"]

# Start date for orders (recent 2 years)
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2025, 12, 31)


def generate_customers(count, regions):
    """Generate customer data with referential integrity to regions."""
    customers = []
    for i in range(1, count + 1):
        region = random.choice(regions)
        signup_years = random.randint(2021, 2025)
        signup_month = random.randint(1, 12)
        signup_day = random.randint(1, 28)  # Safe day range
        signup_date = datetime(signup_years, signup_month, signup_day)

        customer_id = i
        name = random.choice(CUSTOMER_NAMES)
        email = name.lower().replace(" ", "") + random.choice(EMAIL_DOMAINS)

        customers.append({
            "customer_id": customer_id,
            "name": name,
            "email": email,
            "region_id": region["region_id"],
            "signup_date": signup_date.strftime("%Y-%m-%d"),
        })
    return customers


def generate_products(count, categories):
    """Generate product data."""
    products = []
    for i in range(1, count + 1):
        category = random.choice(categories)
        # Generate price that varies by category
        price_base = random.uniform(10, 200)
        # Adjust base price slightly by category for realism
        category_multiplier = {
            "Electronics": 1.5,
            "Clothing": 1.0,
            "Home & Garden": 1.2,
            "Sports & Outdoors": 1.3,
            "Toys & Games": 0.8,
            "Food & Beverage": 0.5,
            "Books": 0.7,
            "Automotive": 2.0,
            "Health & Beauty": 1.1,
            "Office Supplies": 0.9,
        }
        price = round(price_base * category_multiplier.get(category, 1.0), 2)

        # Stock levels vary by product type
        stock = random.randint(5, 500)

        product_id = i
        name = f"Product {category} {i}"

        products.append({
            "product_id": product_id,
            "name": name,
            "category": category,
            "price": price,
            "stock": stock,
        })
    return products


def generate_orders(customers, products, start_date, end_date, count):
    """Generate order data with referential integrity to customers."""
    # Map customer_id to customer record for weight calculation
    customer_weights = [c["customer_id"] for c in customers]

    # Track product prices for order total calculation
    product_price_map = {p["product_id"]: p["price"] for p in products}

    orders = []
    for i in range(1, count + 1):
        customer = random.choices(customers, weights=customer_weights, k=1)[0]
        # Order date within range
        date_range = (end_date - start_date).days
        random_days = random.randint(0, date_range)
        order_date = start_date + timedelta(days=random_days)

        # Generate 1-5 items per order
        num_items = random.randint(1, 5)
        order_items = []
        total_amount = 0

        for _ in range(num_items):
            product = random.choice(products)
            quantity = random.randint(1, 10)
            unit_price = product_price_map[product["product_id"]]
            item_total = quantity * unit_price
            total_amount += item_total

            order_items.append({
                "product_id": product["product_id"],
                "quantity": quantity,
                "unit_price": unit_price,
                "item_total": item_total,
            })

        # 5% of orders have status "cancelled", rest "completed"
        status = "cancelled" if random.random() < 0.05 else "completed"

        order_id = i

        orders.append({
            "order_id": order_id,
            "customer_id": customer["customer_id"],
            "order_date": order_date.strftime("%Y-%m-%d"),
            "total_amount": round(total_amount, 2),
            "status": status,
            "num_items": num_items,
        })
    return orders


def generate_order_items(orders, products):
    """Generate order item records."""
    # Build product price map
    product_price_map = {p["product_id"]: p["price"] for p in products}

    items = []
    for order in orders:
        # Select actual items from the order's items
        for oi in order.get("_order_items", []):
            item_id = len(items) + 1
            items.append({
                "item_id": item_id,
                "order_id": order["order_id"],
                "product_id": oi["product_id"],
                "quantity": oi["quantity"],
                "unit_price": oi["unit_price"],
                "total_price": oi["item_total"],
            })
    return items


def main():
    print("=" * 60)
    print("Retail Sales Analytics - Data Generation")
    print("=" * 60)
    print(f"Random seed: {RANDOM_SEED}")
    print(f"Generating {CUSTOMERS_COUNT} customers...")
    print(f"Generating {PRODUCTS_COUNT} products...")
    print(f"Generating {ORDERS_COUNT} orders...")
    print()

    # 1. Generate regions (hardcoded)
    print("Generating regions...")
    regions_data = REGIONS
    print(f"  Generated {len(regions_data)} regions")

    # 2. Generate customers
    print("Generating customers...")
    customers_data = generate_customers(CUSTOMERS_COUNT, regions_data)
    print(f"  Generated {len(customers_data)} customers")

    # 3. Generate products
    print("Generating products...")
    products_data = generate_products(PRODUCTS_COUNT, PRODUCT_CATEGORIES)
    print(f"  Generated {len(products_data)} products")

    # 4. Mark order items temporarily in orders for later generation
    print("Generating orders...")
    orders_data = generate_orders(customers_data, products_data, START_DATE, END_DATE, ORDERS_COUNT)
    # Attach order items reference for later use
    for i, order in enumerate(orders_data):
        num_items = order["num_items"]
        order_items = []
        product_price_map = {p["product_id"]: p["price"] for p in products_data}
        for _ in range(num_items):
            product = random.choice(products_data)
            quantity = random.randint(1, 10)
            unit_price = product_price_map[product["product_id"]]
            item_total = quantity * unit_price
            order_items.append({
                "product_id": product["product_id"],
                "quantity": quantity,
                "unit_price": unit_price,
                "item_total": item_total,
            })
        order["_order_items"] = order_items
    print(f"  Generated {len(orders_data)} orders with item references")

    # 5. Generate order items (deduplicated)
    print("Generating order items...")
    order_items_data = generate_order_items(orders_data, products_data)
    print(f"  Generated {len(order_items_data)} order items")

    # Create data directory
    os.makedirs("data", exist_ok=True)

    # Save to CSV files
    import csv

    # Write customers
    with open("data/customers.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["customer_id", "name", "email", "region_id", "signup_date"])
        writer.writeheader()
        writer.writerows(customers_data)
    print("  Saved: data/customers.csv")

    # Write products
    with open("data/products.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["product_id", "name", "category", "price", "stock"])
        writer.writeheader()
        writer.writerows(products_data)
    print("  Saved: data/products.csv")

    # Write orders (remove _order_items reference before writing)
    orders_to_write = []
    for order in orders_data:
        order_clean = {k: v for k, v in order.items() if k != "_order_items"}
        orders_to_write.append(order_clean)

    with open("data/orders.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["order_id", "customer_id", "order_date", "total_amount", "status", "num_items"])
        writer.writeheader()
        writer.writerows(orders_to_write)
    print("  Saved: data/orders.csv")

    # Write order items
    with open("data/order_items.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["item_id", "order_id", "product_id", "quantity", "unit_price", "total_price"])
        writer.writeheader()
        writer.writerows(order_items_data)
    print("  Saved: data/order_items.csv")

    # Write regions
    with open("data/regions.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["region_id", "region_name", "sales_target"])
        writer.writeheader()
        writer.writerows(regions_data)
    print("  Saved: data/regions.csv")

    print()
    print("=" * 60)
    print("Data generation complete!")
    print("=" * 60)
    print(f"\nSummary:")
    print(f"  Customers: {len(customers_data)}")
    print(f"  Products: {len(products_data)}")
    print(f"  Orders: {len(orders_data)}")
    print(f"  Order Items: {len(order_items_data)}")
    print(f"  Regions: {len(regions_data)}")
    print(f"\nRandom seed used: {RANDOM_SEED} (set for reproducibility)")
    print("\nFiles generated in data/ directory:")
    for fname in ["customers.csv", "products.csv", "orders.csv", "order_items.csv", "regions.csv"]:
        fpath = os.path.join("data", fname)
        fsize = os.path.getsize(fpath)
        print(f"  {fname}: {fsize:,} bytes")


if __name__ == "__main__":
    main()