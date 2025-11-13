"""
Script to ingest CSV data into SQLite database tables.
"""

import sqlite3
import csv
import os

def ingest_csv_to_table(db_path, csv_path, table_name, columns):
    """
    Ingest data from CSV file into database table.
    
    Args:
        db_path: Path to SQLite database
        csv_path: Path to CSV file
        table_name: Name of the target table
        columns: List of column names in order
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    if not os.path.exists(csv_path):
        print(f"Warning: {csv_path} not found. Skipping...")
        conn.close()
        return 0
    
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        count = 0
        
        for row in reader:
            # Prepare values in the correct order
            values = [row[col] for col in columns]
            placeholders = ','.join(['?' for _ in columns])
            column_names = ','.join(columns)
            
            query = f"INSERT INTO {table_name} ({column_names}) VALUES ({placeholders})"
            cursor.execute(query, values)
            count += 1
        
        conn.commit()
        print(f"Inserted {count} rows into {table_name} from {csv_path}")
    
    conn.close()
    return count

def ingest_all_data():
    """Ingest all CSV files into their respective tables."""
    
    db_path = 'ecom.db'
    
    if not os.path.exists(db_path):
        print(f"Error: Database {db_path} not found. Please run create_tables.py first.")
        return
    
    print("Starting data ingestion...")
    print("-" * 50)
    
    # Ingest users
    ingest_csv_to_table(
        db_path, 
        'data/users.csv', 
        'users', 
        ['user_id', 'name', 'email', 'city']
    )
    
    # Ingest products
    ingest_csv_to_table(
        db_path, 
        'data/products.csv', 
        'products', 
        ['product_id', 'product_name', 'category', 'price']
    )
    
    # Ingest orders
    ingest_csv_to_table(
        db_path, 
        'data/orders.csv', 
        'orders', 
        ['order_id', 'user_id', 'date']
    )
    
    # Ingest order_items
    ingest_csv_to_table(
        db_path, 
        'data/order_items.csv', 
        'order_items', 
        ['order_item_id', 'order_id', 'product_id', 'quantity']
    )
    
    # Ingest payments
    ingest_csv_to_table(
        db_path, 
        'data/payments.csv', 
        'payments', 
        ['payment_id', 'order_id', 'amount', 'method', 'status']
    )
    
    print("-" * 50)
    print("Data ingestion complete!")

if __name__ == "__main__":
    ingest_all_data()

