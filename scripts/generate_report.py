"""
Script to query the ecom.db database and generate a formatted report document.
Creates an HTML file with all query results for easy viewing.
"""

import sqlite3
import os
from datetime import datetime

def generate_html_report(db_path='ecom.db', query_file='queries/report_query.sql', output_file='Ecommerce_Report.html'):
    """
    Generate an HTML report from the database query results.
    
    Args:
        db_path: Path to SQLite database
        query_file: Path to SQL query file
        output_file: Output HTML file path
    """
    if not os.path.exists(db_path):
        print(f"Error: Database {db_path} not found. Please run main.py first.")
        return False
    
    if not os.path.exists(query_file):
        print(f"Error: Query file {query_file} not found.")
        return False
    
    # Connect to database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Read and execute query
    with open(query_file, 'r', encoding='utf-8') as f:
        query = f.read()
    
    cursor.execute(query)
    results = cursor.fetchall()
    column_names = [description[0] for description in cursor.description]
    
    # Get database statistics
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM products")
    product_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM orders")
    order_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM order_items")
    order_item_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM payments")
    payment_count = cursor.fetchone()[0]
    
    # Calculate summary statistics
    cursor.execute("""
        SELECT 
            COUNT(DISTINCT u.user_id) as unique_users,
            COUNT(DISTINCT p.product_id) as unique_products,
            SUM(oi.quantity * p.price) as total_revenue,
            AVG(oi.quantity * p.price) as avg_order_item_value
        FROM 
            users u
            INNER JOIN orders o ON u.user_id = o.user_id
            INNER JOIN order_items oi ON o.order_id = oi.order_id
            INNER JOIN products p ON oi.product_id = p.product_id
    """)
    stats = cursor.fetchone()
    
    # Payment status breakdown
    cursor.execute("""
        SELECT 
            pay.status,
            COUNT(*) as count
        FROM 
            orders o
            INNER JOIN payments pay ON o.order_id = pay.order_id
        GROUP BY pay.status
        ORDER BY count DESC
    """)
    payment_statuses = cursor.fetchall()
    
    conn.close()
    
    # Generate HTML
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>E-Commerce Database Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background-color: white;
            padding: 30px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            border-bottom: 3px solid #4CAF50;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #555;
            margin-top: 30px;
        }}
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin: 20px 0;
        }}
        .stat-card {{
            background-color: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
            border-left: 4px solid #4CAF50;
        }}
        .stat-label {{
            font-size: 12px;
            color: #666;
            text-transform: uppercase;
        }}
        .stat-value {{
            font-size: 24px;
            font-weight: bold;
            color: #333;
            margin-top: 5px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            font-size: 12px;
        }}
        th {{
            background-color: #4CAF50;
            color: white;
            padding: 12px;
            text-align: left;
            font-weight: bold;
            position: sticky;
            top: 0;
        }}
        td {{
            padding: 10px;
            border-bottom: 1px solid #ddd;
        }}
        tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        tr:hover {{
            background-color: #f1f1f1;
        }}
        .payment-status {{
            padding: 4px 8px;
            border-radius: 3px;
            font-weight: bold;
            font-size: 11px;
        }}
        .status-completed {{
            background-color: #4CAF50;
            color: white;
        }}
        .status-pending {{
            background-color: #FF9800;
            color: white;
        }}
        .status-failed {{
            background-color: #f44336;
            color: white;
        }}
        .status-refunded {{
            background-color: #9E9E9E;
            color: white;
        }}
        .summary {{
            background-color: #e8f5e9;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
        }}
        .footer {{
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            color: #666;
            font-size: 12px;
            text-align: center;
        }}
        .amount {{
            text-align: right;
            font-family: 'Courier New', monospace;
        }}
        .quantity {{
            text-align: center;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 E-Commerce Database Report</h1>
        <p><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        
        <h2>Database Statistics</h2>
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">Total Users</div>
                <div class="stat-value">{user_count}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Total Products</div>
                <div class="stat-value">{product_count}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Total Orders</div>
                <div class="stat-value">{order_count}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Total Order Items</div>
                <div class="stat-value">{order_item_count}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Total Payments</div>
                <div class="stat-value">{payment_count}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Unique Users (in orders)</div>
                <div class="stat-value">{stats[0]}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Unique Products (ordered)</div>
                <div class="stat-value">{stats[1]}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Total Revenue</div>
                <div class="stat-value">${stats[2]:,.2f}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Avg Order Item Value</div>
                <div class="stat-value">${stats[3]:,.2f}</div>
            </div>
        </div>
        
        <h2>Payment Status Breakdown</h2>
        <div class="summary">
            <table style="max-width: 400px;">
                <tr>
                    <th>Payment Status</th>
                    <th>Count</th>
                    <th>Percentage</th>
                </tr>
"""
    
    for status, count in payment_statuses:
        percentage = (count / payment_count) * 100
        html_content += f"""
                <tr>
                    <td><span class="payment-status status-{status.lower()}">{status}</span></td>
                    <td class="quantity">{count}</td>
                    <td class="amount">{percentage:.1f}%</td>
                </tr>
"""
    
    html_content += """
            </table>
        </div>
        
        <h2>Detailed Report: User Orders with Products</h2>
        <p><strong>Total Rows:</strong> """ + str(len(results)) + """</p>
        <table>
            <thead>
                <tr>
"""
    
    for col in column_names:
        html_content += f"                    <th>{col.replace('_', ' ').title()}</th>\n"
    
    html_content += """                </tr>
            </thead>
            <tbody>
"""
    
    for row in results:
        html_content += "                <tr>\n"
        for i, val in enumerate(row):
            if column_names[i] == 'payment_status':
                status_class = val.lower().replace(' ', '-')
                html_content += f'                    <td><span class="payment-status status-{status_class}">{val}</span></td>\n'
            elif column_names[i] in ['total_amount', 'amount']:
                html_content += f'                    <td class="amount">${float(val):,.2f}</td>\n'
            elif column_names[i] == 'quantity':
                html_content += f'                    <td class="quantity">{val}</td>\n'
            else:
                html_content += f'                    <td>{val}</td>\n'
        html_content += "                </tr>\n"
    
    html_content += """            </tbody>
        </table>
        
        <div class="footer">
            <p>Report generated from ecom.db database</p>
            <p>Query: Joins users, orders, order_items, products, and payments tables</p>
        </div>
    </div>
</body>
</html>
"""
    
    # Write HTML file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"HTML report generated successfully: {output_file}")
    print(f"Total rows in report: {len(results)}")
    return True

if __name__ == "__main__":
    generate_html_report()

