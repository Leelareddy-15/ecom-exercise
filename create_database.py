import csv
import os
import sqlite3
from pathlib import Path

DB_NAME = "ecommerce.db"
DATA_DIR = Path("data")

CUSTOMERS_FIELDS = ["id", "name", "email", "city", "country"]
CATEGORIES_FIELDS = ["id", "name", "description"]
PRODUCTS_FIELDS = ["id", "name", "category_id", "price", "stock"]
ORDERS_FIELDS = ["id", "customer_id", "order_date", "total_amount", "status"]
ORDER_ITEMS_FIELDS = ["id", "order_id", "product_id", "quantity", "price"]


def read_csv_rows(filename, fieldnames):
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing CSV file: {path}")
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != fieldnames:
            raise ValueError(
                f"Unexpected header in {filename}. Expected {fieldnames}, got {reader.fieldnames}"
            )
        return list(reader)


def prepare_database(conn):
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    cursor.executescript(
        """
        DROP TABLE IF EXISTS order_items;
        DROP TABLE IF EXISTS orders;
        DROP TABLE IF EXISTS products;
        DROP TABLE IF EXISTS categories;
        DROP TABLE IF EXISTS customers;

        CREATE TABLE customers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            city TEXT NOT NULL,
            country TEXT NOT NULL
        );

        CREATE TABLE categories (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            description TEXT
        );

        CREATE TABLE products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category_id INTEGER NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL,
            FOREIGN KEY (category_id) REFERENCES categories(id)
        );

        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            total_amount REAL NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        );

        CREATE TABLE order_items (
            id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        );
        """
    )
    conn.commit()


def insert_data(conn, table, fields, rows, transform=None):
    cursor = conn.cursor()
    placeholders = ",".join(["?"] * len(fields))
    sql = f"INSERT INTO {table} ({','.join(fields)}) VALUES ({placeholders})"
    prepared_rows = []
    for row in rows:
        if transform:
            processed = transform(row)
        else:
            processed = [row[field] for field in fields]
        prepared_rows.append(processed)
    cursor.executemany(sql, prepared_rows)
    conn.commit()


def main():
    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data directory not found: {DATA_DIR}")

    rows_customers = read_csv_rows("customers.csv", CUSTOMERS_FIELDS)
    rows_categories = read_csv_rows("categories.csv", CATEGORIES_FIELDS)
    rows_products = read_csv_rows("products.csv", PRODUCTS_FIELDS)
    rows_orders = read_csv_rows("orders.csv", ORDERS_FIELDS)
    rows_order_items = read_csv_rows("order_items.csv", ORDER_ITEMS_FIELDS)

    if Path(DB_NAME).exists():
        os.remove(DB_NAME)

    conn = sqlite3.connect(DB_NAME)
    try:
        prepare_database(conn)

        insert_data(
            conn,
            "customers",
            CUSTOMERS_FIELDS,
            rows_customers,
            transform=lambda r: [
                int(r["id"]),
                r["name"],
                r["email"],
                r["city"],
                r["country"],
            ],
        )

        insert_data(
            conn,
            "categories",
            CATEGORIES_FIELDS,
            rows_categories,
            transform=lambda r: [
                int(r["id"]),
                r["name"],
                r["description"],
            ],
        )

        insert_data(
            conn,
            "products",
            PRODUCTS_FIELDS,
            rows_products,
            transform=lambda r: [
                int(r["id"]),
                r["name"],
                int(r["category_id"]),
                float(r["price"]),
                int(r["stock"]),
            ],
        )

        insert_data(
            conn,
            "orders",
            ORDERS_FIELDS,
            rows_orders,
            transform=lambda r: [
                int(r["id"]),
                int(r["customer_id"]),
                r["order_date"],
                float(r["total_amount"]),
                r["status"],
            ],
        )

        insert_data(
            conn,
            "order_items",
            ORDER_ITEMS_FIELDS,
            rows_order_items,
            transform=lambda r: [
                int(r["id"]),
                int(r["order_id"]),
                int(r["product_id"]),
                int(r["quantity"]),
                float(r["price"]),
            ],
        )

        print("Database created and data inserted successfully into ecommerce.db")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
