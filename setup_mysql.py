#!/usr/bin/env python3
"""
Phase 3 — MySQL Development
Sets up the retail_analytics database and tables using MySQL Connector/Python.
"""

import os
import csv
import mysql.connector
from mysql.connector import errorcode

# Configuration from environment variables with defaults
MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", "3306"))
MYSQL_USER = os.getenv("MYSQL_USER", "retail_user")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "Retail2024!")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "retail_analytics")

print("=" * 60)
print("Phase 3 — MySQL Development")
print("=" * 60)
print(f"Connecting to MySQL at {MYSQL_HOST}:{MYSQL_PORT} as {MYSQL_USER}")
print(f"Database: {MYSQL_DATABASE}")

try:
    # Connect to MySQL server (without specifying database initially)
    connection = mysql.connector.connect(
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
    )
    print("✅ Successfully connected to MySQL server")

    cursor = connection.cursor()

    # 1. Create database if not exists
    print("\n📊 Creating database 'retail_analytics'...")
    try:
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DATABASE} DEFAULT CHARACTER SET utf8mb4 DEFAULT COLLATE utf8mb4_unicode_ci")
        print(f"  ✅ Database '{MYSQL_DATABASE}' created/verified")
    except errorcode as err:
        print(f"  ❌ Error creating database: {err}")
        exit(1)

    # Use the database
    cursor.execute(f"USE {MYSQL_DATABASE}")

    # 2. Create regions table
    print("\n🗺️  Creating 'regions' table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS regions (
            region_id INT PRIMARY KEY,
            region_name VARCHAR(50) NOT NULL,
            sales_target DECIMAL(12, 2) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) ENGINE=InnoDB
    """)
    print("  ✅ 'regions' table created")

    # 3. Create customers table
    print("\n👥 Creating 'customers' table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            region_id INT,
            signup_date DATE,
            FOREIGN KEY (region_id) REFERENCES regions(region_id),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            INDEX idx_region (region_id)
        ) ENGINE=InnoDB
    """)
    print("  ✅ 'customers' table created")

    # 4. Create products table
    print("\n🛍️  Creating 'products' table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id INT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            category VARCHAR(50) NOT NULL,
            price DECIMAL(10, 2) NOT NULL,
            stock INT DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            INDEX idx_category (category)
        ) ENGINE=InnoDB
    """)
    print("  ✅ 'products' table created")

    # 5. Create orders table
    print("\n📦 Creating 'orders' table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INT PRIMARY KEY,
            customer_id INT,
            order_date DATE NOT NULL,
            total_amount DECIMAL(12, 2) NOT NULL,
            status ENUM('completed', 'cancelled', 'returned') NOT NULL DEFAULT 'completed',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
            INDEX idx_customer (customer_id),
            INDEX idx_date (order_date),
            INDEX idx_status (status)
        ) ENGINE=InnoDB
    """)
    print("  ✅ 'orders' table created")

    # 6. Create order_items table
    print("\n📋 Creating 'order_items' table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            item_id INT AUTO_INCREMENT PRIMARY KEY,
            order_id INT,
            product_id INT,
            quantity INT NOT NULL,
            unit_price DECIMAL(10, 2) NOT NULL,
            total_price DECIMAL(12, 2) NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id),
            INDEX idx_order (order_id),
            INDEX idx_product (product_id)
        ) ENGINE=InnoDB
    """)
    print("  ✅ 'order_items' table created")

    # 7. Load data from CSV files
    print("\n📥 Loading data from CSV files...")

    # Load regions
    print("  Loading regions...")
    with open("data/regions.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cursor.execute(
                "INSERT IGNORE INTO regions (region_id, region_name, sales_target) VALUES (%s, %s, %s)",
                (int(row["region_id"]), row["region_name"], float(row["sales_target"])),
            )
    print(f"    Loaded {cursor.rowcount} regions")

    # Load customers
    print("  Loading customers...")
    with open("data/customers.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cursor.execute(
                "INSERT IGNORE INTO customers (customer_id, name, email, region_id, signup_date) VALUES (%s, %s, %s, %s, %s)",
                (int(row["customer_id"]), row["name"], row["email"], int(row["region_id"]), row["signup_date"]),
            )
    print(f"    Loaded {cursor.rowcount} customers")

    # Load products
    print("  Loading products...")
    with open("data/products.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cursor.execute(
                "INSERT IGNORE INTO products (product_id, name, category, price, stock) VALUES (%s, %s, %s, %s, %s)",
                (int(row["product_id"]), row["name"], row["category"], float(row["price"]), int(row["stock"])),
            )
    print(f"    Loaded {cursor.rowcount} products")

    # Load order items
    print("  Loading order items...")
    with open("data/order_items.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cursor.execute(
                "INSERT IGNORE INTO order_items (order_id, product_id, quantity, unit_price, total_price) VALUES (%s, %s, %s, %s, %s)",
                (int(row["order_id"]), int(row["product_id"]), int(row["quantity"]), float(row["unit_price"]), float(row["total_price"])),
            )
    print(f"    Loaded {cursor.rowcount} order items")

    # Load orders (last due to foreign key dependencies)
    print("  Loading orders...")
    with open("data/orders.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cursor.execute(
                "INSERT IGNORE INTO orders (order_id, customer_id, order_date, total_amount, status, num_items) VALUES (%s, %s, %s, %s, %s, %s)",
                (int(row["order_id"]), int(row["customer_id"]), row["order_date"], float(row["total_amount"]), row["status"], int(row["num_items"])),
            )
    print(f"    Loaded {cursor.rowcount} orders")

    # Commit all changes
    connection.commit()
    print("\n✅ All data committed to MySQL")

    # 8. Verify data
    print("\n🔍 Verifying data integrity...")
    cursor.execute("SELECT COUNT(*) FROM regions")
    print(f"  regions: {cursor.fetchone()[0]} rows")
    cursor.execute("SELECT COUNT(*) FROM customers")
    print(f"  customers: {cursor.fetchone()[0]} rows")
    cursor.execute("SELECT COUNT(*) FROM products")
    print(f"  products: {cursor.fetchone()[0]} rows")
    cursor.execute("SELECT COUNT(*) FROM orders")
    print(f"  orders: {cursor.fetchone()[0]} rows")
    cursor.execute("SELECT COUNT(*) FROM order_items")
    print(f"  order_items: {cursor.fetchone()[0]} rows")

    # Verify referential integrity
    cursor.execute("""
        SELECT COUNT(*) AS orphan_orders
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """)
    orphans = cursor.fetchone()[0]
    if orphans > 0:
        print(f"  ⚠️  {orphans} orders with invalid customer references")
    else:
        print("  ✅ All orders have valid customer references")

    cursor.execute("""
        SELECT COUNT(*) AS orphan_items
        FROM order_items oi
        LEFT JOIN orders o ON oi.order_id = o.order_id
        WHERE o.order_id IS NULL
    """)
    orphans = cursor.fetchone()[0]
    if orphans > 0:
        print(f"  ⚠️  {orphans} order items with invalid order references")
    else:
        print("  ✅ All order items have valid order references")

    # Show sample queries
    print("\n📊 Sample queries:")
    print("  Top 5 customers by total spend:")
    cursor.execute("""
        SELECT c.name, SUM(o.total_amount) AS total_spent
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        WHERE o.status = 'completed'
        GROUP BY c.customer_id
        ORDER BY total_spent DESC
        LIMIT 5
    """)
    for row in cursor.fetchall():
        print(f"    {row[0]}: ${row[1]:,.2f}")

    # Close resources
    cursor.close()
    connection.close()
    print("\n" + "=" * 60)
    print("MySQL Development complete!")
    print("=" * 60)

except mysql.connector.Error as err:
    print(f"❌ MySQL Error: {err}")
    print("\n💡 Troubleshooting:")
    print("  1. Ensure MySQL Server is running")
    print("  2. Verify credentials in .env or environment variables")
    print("  3. Check that retail_user exists with proper privileges")
    exit(1)