import pandas as pd
import numpy as np

# --- products.csv ---
products = pd.DataFrame({
    'product_id': [101, 102, 103, 104, 105],
    'product_name': ['Rice 5kg', 'Surf Excel', 'Maggi Noodles', 'Amul Butter', 'Colgate'],
    'category': ['Grocery', 'Household', 'Grocery', 'Dairy', 'Personal Care'],
    'price': [250.0, 180.0, 45.0, 55.0, 90.0]
})
products.to_csv('products.csv', index=False)

# --- stores.csv ---
stores = pd.DataFrame({
    'store_id': [1, 2, 3, 4],
    'store_name': ['RetailMart Jaipur', 'RetailMart Mumbai', 'RetailMart Delhi', 'RetailMart Pune'],
    'city': ['Jaipur', 'Mumbai', 'Delhi', 'Pune'],
    'region': ['North', 'West', 'North', 'West']
})
stores.to_csv('stores.csv', index=False)

# --- sales_data.csv (with missing values + duplicates) ---
sales = pd.DataFrame({
    'sale_id':    [1,   2,   3,   4,   5,   6,   7,   8,   9,   10,  11,  12,  13],
    'store_id':   [1,   2,   1,   3,   4,   2,   3,   1,   4,   2,   1,   2,   1 ],
    'product_id': [101, 102, 103, 104, 101, 105, 102, 103, 104, 101, 105, 103, 101],
    'quantity':   [2,   1,   None,5,   3,   2,   4,   None,1,   2,   3,   1,   2 ],
    'sale_date':  ['2024-01-01','2024-01-01','2024-01-02','2024-01-02',
                   '2024-01-03','2024-01-03','2024-01-04','2024-01-04',
                   '2024-01-05','2024-01-05','2024-01-06','2024-01-06','2024-01-01'],
    'amount':     [500, 180, 90, 275, 750, None, 720, 45, 55, 500, 270, None, 500]
})

# Add 2 duplicate rows (copy of row index 0 and 1)
duplicates = sales.iloc[[0, 1]]
sales = pd.concat([sales, duplicates], ignore_index=True)

sales.to_csv('sales_data.csv', index=False)

print("All 3 CSV files created successfully!")
print(f"sales_data shape: {sales.shape}")