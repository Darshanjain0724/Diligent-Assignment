"""
Standalone script to generate a report document from the ecom.db database.
Run this script after main.py has created the database.

This will create: Ecommerce_Report.html
Open the HTML file in any web browser to view the report.
"""

from scripts.generate_report import generate_html_report

if __name__ == "__main__":
    print("=" * 80)
    print("GENERATING E-COMMERCE REPORT DOCUMENT")
    print("=" * 80)
    print()
    
    success = generate_html_report(
        db_path='ecom.db',
        query_file='queries/report_query.sql',
        output_file='Ecommerce_Report.html'
    )
    
    if success:
        print()
        print("=" * 80)
        print("SUCCESS!")
        print("=" * 80)
        print("Report file: Ecommerce_Report.html")
        print("Open this file in any web browser to view the report.")
        print("The report includes:")
        print("  - Database statistics")
        print("  - Payment status breakdown")
        print("  - Complete query results with all order details")
    else:
        print()
        print("=" * 80)
        print("ERROR: Could not generate report")
        print("=" * 80)
        print("Make sure you have run main.py first to create the database.")

