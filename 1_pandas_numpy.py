"""
Challenge 1: Pandas + NumPy

Goal:
Clean and analyze sales data using Pandas and NumPy.

Tasks:
1. Normalize product names (lowercase, trim spaces).
2. Compute total revenue per product.
3. Sort and print the top 3 products.
4. Use at least one NumPy vectorized operation.

Expected output: A summary DataFrame showing products and total revenue.
"""

import pandas as pd
import numpy as np

data = {
    "product": [" apple ", "Banana", "APPLE", "orange", "banana", "Orange"],
    "price": [10, 8, 10, 7, 8, 7],
    "quantity": [2, 5, 3, 8, 2, 4]
}


# TODO: Implement your solution below.

# Final expected output:
# product	revenue
# orange	84
# banana	56
# apple	    50