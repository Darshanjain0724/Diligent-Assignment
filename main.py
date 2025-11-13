"""
Main script to run the entire e-commerce data pipeline end-to-end.
This script orchestrates:
1. Data generation (CSV files)
2. Database creation
3. Data ingestion
4. Query execution and reporting
"""

import os
import sys
import sqlite3
from scripts.generate_data import (
    generate_users, generate_products, generate_orders, 
    generate_order_items, generate_payments
)
from scripts.create_tables import create_database
from scripts.ingest_data import ingest_all_data
from scripts.generate_report import generate_html_report

def run_query_and_display(db_path, query_file):
    """
    Execute SQL query from file and display results.
    
    Args:
        db_path: Path to SQLite database
        query_file: Path to SQL query file
    """
    if not os.path.exists(query_file):
        print(f"Error: Query file {query_file} not found.")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    with open(query_file, 'r', encoding='utf-8') as f:
        query = f.read()
    
    print("\n" + "=" * 80)
    print("EXECUTING REPORT QUERY")
    print("=" * 80)
    
    cursor.execute(query)
    results = cursor.fetchall()
    
    # Get column names
    column_names = [description[0] for description in cursor.description]
    
    # Display header
    header = " | ".join(f"{col:20}" for col in column_names)
    print(header)
    print("-" * len(header))
    
    # Display results (limit to first 20 for readability)
    display_count = min(20, len(results))
    for i, row in enumerate(results[:display_count]):
        row_str = " | ".join(f"{str(val):20}" for val in row)
        print(row_str)
    
    if len(results) > display_count:
        print(f"\n... and {len(results) - display_count} more rows")
    
    print(f"\nTotal rows returned: {len(results)}")
    print("=" * 80)
    
    conn.close()

def main():
    """Main execution function."""
    print("=" * 80)
    print("E-COMMERCE DATA PIPELINE")
    print("=" * 80)
    print()
    
    # Step 1: Create data directory if it doesn't exist
    if not os.path.exists('data'):
        os.makedirs('data')
        print("Created 'data' directory")
    
    # Step 2: Generate CSV data files
    print("\n[STEP 1] Generating synthetic CSV data files...")
    print("-" * 80)
    try:
        generate_users(100)
        generate_products(50)
        generate_orders(200, 100)
        generate_order_items(400, 200, 50)
        generate_payments(200)
        print("[OK] Data generation complete!")
    except Exception as e:
        print(f"[ERROR] Error generating data: {e}")
        sys.exit(1)
    
    # Step 3: Create database and tables
    print("\n[STEP 2] Creating SQLite database and tables...")
    print("-" * 80)
    try:
        create_database()
        print("[OK] Database creation complete!")
    except Exception as e:
        print(f"[ERROR] Error creating database: {e}")
        sys.exit(1)
    
    # Step 4: Ingest CSV data into database
    print("\n[STEP 3] Ingesting CSV data into database...")
    print("-" * 80)
    try:
        ingest_all_data()
        print("[OK] Data ingestion complete!")
    except Exception as e:
        print(f"[ERROR] Error ingesting data: {e}")
        sys.exit(1)
    
    # Step 5: Execute report query
    print("\n[STEP 4] Executing report query...")
    print("-" * 80)
    try:
        run_query_and_display('ecom.db', 'queries/report_query.sql')
        print("[OK] Query execution complete!")
    except Exception as e:
        print(f"[ERROR] Error executing query: {e}")
        sys.exit(1)
    
    # Step 6: Generate HTML report document
    print("\n[STEP 5] Generating HTML report document...")
    print("-" * 80)
    try:
        generate_html_report('ecom.db', 'queries/report_query.sql', 'Ecommerce_Report.html')
        print("[OK] HTML report generated successfully!")
    except Exception as e:
        print(f"[ERROR] Error generating report: {e}")
        # Don't exit on report generation error, as it's optional
    
    print("\n" + "=" * 80)
    print("PIPELINE EXECUTION COMPLETE!")
    print("=" * 80)
    print("\nDatabase file: ecom.db")
    print("HTML Report: Ecommerce_Report.html (open in any web browser)")
    print("You can now query the database using any SQLite client.")
    print()

if __name__ == "__main__":
    main()

