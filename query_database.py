import csv
import sqlite3
from pathlib import Path

DB_NAME = "ecommerce.db"
OUTPUT_CSV = "output.csv"

JOIN_QUERY = """
SELECT
    c.name AS customer_name,
    o.id AS order_id,
    o.order_date,
    p.name AS product_name,
    oi.quantity,
    ROUND(oi.quantity * oi.price, 2) AS line_total,
    o.total_amount AS order_total
FROM order_items AS oi
JOIN orders AS o ON oi.order_id = o.id
JOIN customers AS c ON o.customer_id = c.id
JOIN products AS p ON oi.product_id = p.id
ORDER BY c.name, o.order_date, o.id, p.name;
"""

REVENUE_QUERY = """
SELECT
    c.name AS customer_name,
    ROUND(SUM(o.total_amount), 2) AS total_revenue
FROM customers AS c
JOIN orders AS o ON o.customer_id = c.id
GROUP BY c.id, c.name
ORDER BY total_revenue DESC;
"""


def fetch_all(cursor, query):
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    rows = cursor.fetchall()
    return columns, rows


def write_csv(path, headers, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def print_top_customers(revenue_rows, limit=10):
    print("Top customers by total revenue:")
    for idx, row in enumerate(revenue_rows[:limit], start=1):
        name, revenue = row
        print(f"{idx:2d}. {name} - ${revenue:.2f}")


def main():
    if not Path(DB_NAME).exists():
        raise FileNotFoundError(f"Database {DB_NAME} not found. Run create_database.py first.")

    conn = sqlite3.connect(DB_NAME)
    try:
        cursor = conn.cursor()

        join_headers, join_rows = fetch_all(cursor, JOIN_QUERY)
        write_csv(OUTPUT_CSV, join_headers, join_rows)

        revenue_headers, revenue_rows = fetch_all(cursor, REVENUE_QUERY)
        print_top_customers(revenue_rows, limit=10)
        print(f"\nFull revenue breakdown available in {OUTPUT_CSV}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
