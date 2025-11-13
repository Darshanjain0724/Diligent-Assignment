# E-Commerce Data Pipeline

A complete Python-based e-commerce data pipeline that generates synthetic data, creates a SQLite database, ingests CSV data, and executes complex SQL queries.

## Project Structure

```
.
├── data/                    # Generated CSV data files
│   ├── users.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── payments.csv
├── scripts/                 # Python scripts
│   ├── generate_data.py     # Generates synthetic CSV data
│   ├── create_tables.py     # Creates SQLite database and tables
│   ├── ingest_data.py       # Ingests CSV data into database
│   └── generate_report.py   # Generates HTML report document
├── queries/                 # SQL query files
│   └── report_query.sql     # Main report query with joins
├── main.py                  # Main orchestration script
├── generate_document.py     # Standalone script to generate report
├── ecom.db                  # SQLite database (generated)
├── Ecommerce_Report.html    # HTML report document (generated)
└── README.md                # This file
```

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Quick Start

### Option 1: Run Everything at Once (Recommended)

Simply run the main script:

```bash
python main.py
```

This will:
1. Generate all CSV data files
2. Create the SQLite database and tables
3. Ingest all CSV data into the database
4. Execute the report query and display results
5. Generate an HTML report document (Ecommerce_Report.html)

### Option 2: Run Steps Individually

If you prefer to run each step separately:

```bash
# Step 1: Generate CSV data
python scripts/generate_data.py

# Step 2: Create database and tables
python scripts/create_tables.py

# Step 3: Ingest CSV data
python scripts/ingest_data.py

# Step 4: Query the database (using SQLite CLI)
sqlite3 ecom.db < queries/report_query.sql
```

## Data Schema

### users.csv
- `user_id` (INTEGER, PRIMARY KEY)
- `name` (TEXT)
- `email` (TEXT)
- `city` (TEXT)

### products.csv
- `product_id` (INTEGER, PRIMARY KEY)
- `product_name` (TEXT)
- `category` (TEXT)
- `price` (REAL)

### orders.csv
- `order_id` (INTEGER, PRIMARY KEY)
- `user_id` (INTEGER, FOREIGN KEY → users.user_id)
- `date` (TEXT, format: YYYY-MM-DD)

### order_items.csv
- `order_item_id` (INTEGER, PRIMARY KEY)
- `order_id` (INTEGER, FOREIGN KEY → orders.order_id)
- `product_id` (INTEGER, FOREIGN KEY → products.product_id)
- `quantity` (INTEGER)

### payments.csv
- `payment_id` (INTEGER, PRIMARY KEY)
- `order_id` (INTEGER, FOREIGN KEY → orders.order_id)
- `amount` (REAL)
- `method` (TEXT)
- `status` (TEXT: Completed, Pending, Failed, Refunded)

## SQL Query

The main report query (`queries/report_query.sql`) joins all tables to produce:

- **user_name**: Name of the user
- **product_name**: Name of the product
- **quantity**: Quantity ordered
- **total_amount**: Calculated as quantity × product price
- **payment_status**: Status of the payment

### Query Structure

```sql
SELECT 
    u.name AS user_name,
    p.product_name,
    oi.quantity,
    (oi.quantity * p.price) AS total_amount,
    pay.status AS payment_status
FROM 
    users u
    INNER JOIN orders o ON u.user_id = o.user_id
    INNER JOIN order_items oi ON o.order_id = oi.order_id
    INNER JOIN products p ON oi.product_id = p.product_id
    INNER JOIN payments pay ON o.order_id = pay.order_id
ORDER BY 
    u.name, o.order_id, p.product_name;
```

## Example Output

When you run `main.py`, you'll see output like:

```
================================================================================
E-COMMERCE DATA PIPELINE
================================================================================

[STEP 1] Generating synthetic CSV data files...
--------------------------------------------------------------------------------
Generated 100 users in data/users.csv
Generated 50 products in data/products.csv
Generated 200 orders in data/orders.csv
Generated 400 order items in data/order_items.csv
Generated 200 payments in data/payments.csv
[OK] Data generation complete!

[STEP 2] Creating SQLite database and tables...
--------------------------------------------------------------------------------
Database 'ecom.db' created successfully with all tables!
[OK] Database creation complete!

[STEP 3] Ingesting CSV data into database...
--------------------------------------------------------------------------------
Inserted 100 rows into users from data/users.csv
Inserted 50 rows into products from data/products.csv
Inserted 200 rows into orders from data/orders.csv
Inserted 400 rows into order_items from data/order_items.csv
Inserted 200 rows into payments from data/payments.csv
[OK] Data ingestion complete!

[STEP 4] Executing report query...
--------------------------------------------------------------------------------
================================================================================
EXECUTING REPORT QUERY
================================================================================
user_name            | product_name         | quantity            | total_amount         | payment_status      
--------------------------------------------------------------------------------
Alice Johnson        | Laptop Pro 15        | 2                   | 1598.0               | Completed           
Alice Johnson        | Wireless Mouse       | 1                   | 45.99                | Completed           
...
Total rows returned: 400
================================================================================
```

## Viewing the Report Document

After running `main.py`, an HTML report document (`Ecommerce_Report.html`) is automatically generated. This document includes:

- **Database Statistics**: Summary of all tables and key metrics
- **Payment Status Breakdown**: Distribution of payment statuses
- **Complete Query Results**: All 400 rows with formatted data
- **Professional Formatting**: Color-coded status badges, formatted amounts, and responsive design

### To View the Report:

1. **Automatic**: The report is generated when you run `main.py`
2. **Manual**: Run `python generate_document.py` to regenerate the report
3. **Open**: Double-click `Ecommerce_Report.html` to open in your default web browser

The HTML file can be:
- Opened in any web browser (Chrome, Firefox, Edge, etc.)
- Shared with others
- Printed or saved as PDF from the browser
- Opened in Microsoft Word (File → Open → select HTML file)

## Querying the Database

You can query the database using the SQLite command-line tool:

```bash
sqlite3 ecom.db
```

Then run SQL queries:

```sql
-- View all tables
.tables

-- Count records in each table
SELECT 'users' AS table_name, COUNT(*) AS count FROM users
UNION ALL
SELECT 'products', COUNT(*) FROM products
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL
SELECT 'payments', COUNT(*) FROM payments;

-- Run the report query
.read queries/report_query.sql
```

## Customization

### Changing Data Volume

Edit `main.py` to adjust the number of records:

```python
generate_users(100)      # Change to desired number
generate_products(50)     # Change to desired number
generate_orders(200, 100) # Change to desired number
```

### Adding More Data

You can modify `scripts/generate_data.py` to:
- Add more cities, names, or product categories
- Adjust price ranges
- Change date ranges for orders

## Notes

- The database file `ecom.db` will be recreated each time you run the pipeline
- CSV files in the `data/` directory are overwritten on each run
- All foreign key relationships are properly maintained
- The data is synthetic and randomly generated (with seed=42 for reproducibility)

## Troubleshooting

1. **Import errors**: Make sure you're running from the project root directory
2. **File not found**: Ensure the `data/` and `queries/` directories exist
3. **Database locked**: Close any other connections to `ecom.db` before running

## License

This project is created for assignment purposes.

