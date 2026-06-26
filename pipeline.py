import pandas as pd
import numpy as np
import sqlite3


def run_pipeline():
    try:
        # --- Step 1: Load data ---
        print("\n--- Step 1: Loading data ---")
        sales_df = pd.read_csv('sales_data.csv')
        products_df = pd.read_csv('products.csv')
        stores_df = pd.read_csv('stores.csv')

        print("=== SALES DATA ===")
        print(f"Shape: {sales_df.shape}")
        print(sales_df.head(5))

        print("\n=== PRODUCTS ===")
        print(f"Shape: {products_df.shape}")
        print(products_df.head(5))

        print("\n=== STORES ===")
        print(f"Shape: {stores_df.shape}")
        print(stores_df.head(5))

        print("\n=== MISSING VALUES ===")
        print("Sales nulls:\n", sales_df.isnull().sum())
        print("\nProducts nulls:\n", products_df.isnull().sum())
        print("\nStores nulls:\n", stores_df.isnull().sum())

        # --- Step 2: Clean data ---
        print("\n--- Step 2: Cleaning data ---")

        before = sales_df.shape[0]
        sales_df = sales_df.drop_duplicates()
        after = sales_df.shape[0]
        print(f"Duplicates removed: {before - after}")
        print(f"Rows after dedup: {after}")

        sales_df['quantity'] = sales_df['quantity'].fillna(0)
        sales_df = sales_df.dropna(subset=['amount'])
        print(f"Cleaned shape: {sales_df.shape}")

        sales_df['sale_date'] = pd.to_datetime(sales_df['sale_date'])
        sales_df['amount'] = sales_df['amount'].astype(float)
        print(f"Data types after conversion:\n{sales_df.dtypes}")

        # --- Step 3: Transform data ---
        print("\n--- Step 3: Transforming data ---")

        final_df = sales_df.merge(stores_df, on='store_id', how='left') \
                           .merge(products_df, on='product_id', how='left')
        print(f"Merged shape: {final_df.shape}")
        print(final_df.head())

        final_df['total_revenue'] = final_df['quantity'] * final_df['price']
        print(f"\nTotal Revenue Stats:")
        print(f"  Mean : {np.mean(final_df['total_revenue']):.2f}")
        print(f"  Max  : {np.max(final_df['total_revenue']):.2f}")
        print(f"  Min  : {np.min(final_df['total_revenue']):.2f}")

        city_revenue = final_df.groupby('city')['total_revenue'].sum().sort_values(ascending=False)
        print(f"\nRevenue by City:\n{city_revenue}")

        # --- Step 4: Load to SQLite ---
        print("\n--- Step 4: Loading to database ---")

        conn = sqlite3.connect('retail_sales.db')
        final_df.to_sql('retail_sales', conn, if_exists='replace', index=False)
        print("Table 'retail_sales' created successfully")

        query_top3 = """
        SELECT product_name, SUM(quantity) as total_quantity
        FROM retail_sales
        GROUP BY product_name
        ORDER BY total_quantity DESC
        LIMIT 3
        """
        top3 = pd.read_sql_query(query_top3, conn)
        print(f"\nTop 3 Best Selling Products:\n{top3}")

        query_store_day = """
        SELECT store_name, DATE(sale_date) as sale_date, SUM(amount) as total_revenue
        FROM retail_sales
        GROUP BY store_name, DATE(sale_date)
        ORDER BY store_name, sale_date
        """
        store_day = pd.read_sql_query(query_store_day, conn)
        print(f"\nRevenue per Store per Day:\n{store_day}")

        # --- Step 5: Summary report ---
        print("\n--- Step 5: Summary Report ---")
        print(f"Total Transactions : {len(final_df)}")
        print(f"Total Revenue      : {final_df['total_revenue'].sum():.2f}")
        print(f"Top Selling City   : {city_revenue.index[0]}")
        print(f"Top Selling Product: {top3.iloc[0]['product_name']}")

        conn.close()
        print("\nPipeline completed successfully!")

    except FileNotFoundError as e:
        print(f"Error: File not found — {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")


run_pipeline()
