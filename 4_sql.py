"""
Challenge 4: SQL + Pandas Integration

Goal:
Use SQLite and Pandas together to query, transform, and display data.

Tasks:
1. Create an in-memory SQLite database and a 'sales' table.
2. Insert a few records for different products (product, price, quantity).
3. Write a SQL query to calculate total revenue per product.
4. Use Pandas to load and sort the query results.
5. Display the final DataFrame neatly.

Bonus:
Add a new record dynamically and re-run your query to show the updated results.
"""

import sqlite3
import pandas as pd


def create_database():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE sales (
            product TEXT,
            price REAL,
            quantity INT
        )
    """)

    cursor.executemany("""
        INSERT INTO sales VALUES (?, ?, ?)""",
        [
            ("apple", 10, 2),
            ("banana", 8, 5),
            ("orange", 7, 3),
            ("apple", 10, 4),
        ]
    )

    conn.commit()
    return conn


def query_revenue(conn):
    """Query total revenue per product."""
    # TODO: Write a SQL query that returns total revenue per product
    # The query should calculate SUM(price * quantity) for each product
    # and return results sorted by total revenue in descending order.

    query = "" 
    df = pd.read_sql_query(query,conn)
    return df


if __name__ == "__main__":
    conn = create_database()
    df = query_revenue(conn)

    print(df)

    conn.close()


# Final expected output:

# product  total_revenue
# apple              60
# banana             40
# orange             21
