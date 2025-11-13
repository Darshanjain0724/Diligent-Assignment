"""
Script to generate synthetic e-commerce CSV data files.
Generates realistic data for users, products, orders, order_items, and payments.
"""

import csv
import random
from datetime import datetime, timedelta

# Seed for reproducibility
random.seed(42)

# Sample data for generation
CITIES = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", 
          "San Antonio", "San Diego", "Dallas", "San Jose", "Austin", "Jacksonville",
          "Fort Worth", "Columbus", "Charlotte", "San Francisco", "Indianapolis", 
          "Seattle", "Denver", "Boston"]

FIRST_NAMES = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", 
               "Linda", "William", "Elizabeth", "David", "Barbara", "Richard", "Susan",
               "Joseph", "Jessica", "Thomas", "Sarah", "Christopher", "Karen"]

LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
              "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Wilson", 
              "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee"]

PRODUCT_CATEGORIES = ["Electronics", "Clothing", "Books", "Home & Garden", "Sports",
                      "Toys", "Beauty", "Automotive", "Food & Beverage", "Health"]

PRODUCT_NAMES = {
    "Electronics": ["Laptop Pro 15", "Wireless Mouse", "USB-C Cable", "Bluetooth Speaker", 
                    "Smart Watch", "Tablet 10", "Phone Case", "Power Bank", "Headphones", "Keyboard"],
    "Clothing": ["Cotton T-Shirt", "Denim Jeans", "Running Shoes", "Winter Jacket", 
                 "Summer Dress", "Baseball Cap", "Socks Pack", "Leather Belt", "Sunglasses", "Backpack"],
    "Books": ["Python Programming", "Data Science Guide", "Fiction Novel", "Cookbook", 
              "History Book", "Biography", "Self-Help", "Mystery Thriller", "Sci-Fi", "Poetry"],
    "Home & Garden": ["Coffee Maker", "Garden Tools", "Plant Pot", "LED Bulbs", 
                      "Kitchen Knife Set", "Towels Set", "Candles", "Picture Frame", "Vase", "Rug"],
    "Sports": ["Yoga Mat", "Dumbbells", "Basketball", "Tennis Racket", "Running Shorts",
               "Water Bottle", "Gym Bag", "Resistance Bands", "Jump Rope", "Fitness Tracker"],
    "Toys": ["Building Blocks", "Action Figure", "Board Game", "Puzzle 1000", "RC Car",
             "Doll House", "Art Supplies", "Musical Toy", "Science Kit", "Stuffed Animal"],
    "Beauty": ["Face Cream", "Lipstick", "Shampoo", "Perfume", "Sunscreen", "Makeup Brush",
               "Nail Polish", "Face Mask", "Serum", "Body Lotion"],
    "Automotive": ["Car Phone Mount", "Dash Cam", "Tire Pressure Gauge", "Car Charger",
                   "Floor Mats", "Air Freshener", "Car Cover", "Jump Starter", "Tool Kit", "Wiper Blades"],
    "Food & Beverage": ["Organic Coffee", "Green Tea", "Protein Bars", "Dark Chocolate",
                        "Olive Oil", "Honey", "Nuts Mix", "Dried Fruits", "Granola", "Spice Set"],
    "Health": ["Vitamins", "Protein Powder", "Yoga Block", "Foam Roller", "Massage Ball",
               "First Aid Kit", "Thermometer", "Blood Pressure Monitor", "Scale", "Resistance Bands"]
}

PAYMENT_METHODS = ["Credit Card", "Debit Card", "PayPal", "Bank Transfer", "Cash on Delivery"]
PAYMENT_STATUSES = ["Completed", "Pending", "Failed", "Refunded"]

def generate_users(num_users=100):
    """Generate users.csv"""
    users = []
    for i in range(1, num_users + 1):
        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)
        name = f"{first_name} {last_name}"
        email = f"{first_name.lower()}.{last_name.lower()}{i}@email.com"
        city = random.choice(CITIES)
        users.append([i, name, email, city])
    
    with open('data/users.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['user_id', 'name', 'email', 'city'])
        writer.writerows(users)
    print(f"Generated {num_users} users in data/users.csv")

def generate_products(num_products=50):
    """Generate products.csv"""
    products = []
    product_id = 1
    for category in PRODUCT_CATEGORIES:
        category_products = PRODUCT_NAMES[category]
        for product_name in category_products:
            # Price between $10 and $500
            price = round(random.uniform(10, 500), 2)
            products.append([product_id, product_name, category, price])
            product_id += 1
            if product_id > num_products:
                break
        if product_id > num_products:
            break
    
    with open('data/products.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['product_id', 'product_name', 'category', 'price'])
        writer.writerows(products)
    print(f"Generated {len(products)} products in data/products.csv")

def generate_orders(num_orders=200, num_users=100):
    """Generate orders.csv"""
    orders = []
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 12, 31)
    
    for i in range(1, num_orders + 1):
        user_id = random.randint(1, num_users)
        # Random date between start and end
        days_between = (end_date - start_date).days
        random_days = random.randint(0, days_between)
        order_date = (start_date + timedelta(days=random_days)).strftime('%Y-%m-%d')
        orders.append([i, user_id, order_date])
    
    with open('data/orders.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['order_id', 'user_id', 'date'])
        writer.writerows(orders)
    print(f"Generated {num_orders} orders in data/orders.csv")

def generate_order_items(num_order_items=400, num_orders=200, num_products=50):
    """Generate order_items.csv"""
    order_items = []
    order_item_id = 1
    
    # Create order items for each order (1-5 items per order)
    for order_id in range(1, num_orders + 1):
        num_items = random.randint(1, 5)
        for _ in range(num_items):
            product_id = random.randint(1, num_products)
            quantity = random.randint(1, 5)
            order_items.append([order_item_id, order_id, product_id, quantity])
            order_item_id += 1
            if order_item_id > num_order_items:
                break
        if order_item_id > num_order_items:
            break
    
    with open('data/order_items.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['order_item_id', 'order_id', 'product_id', 'quantity'])
        writer.writerows(order_items)
    print(f"Generated {len(order_items)} order items in data/order_items.csv")

def generate_payments(num_orders=200):
    """Generate payments.csv"""
    payments = []
    payment_id = 1
    
    # Create a payment for each order
    for order_id in range(1, num_orders + 1):
        # Amount will be calculated from order_items, but for now generate random
        amount = round(random.uniform(20, 1000), 2)
        method = random.choice(PAYMENT_METHODS)
        status = random.choice(PAYMENT_STATUSES)
        payments.append([payment_id, order_id, amount, method, status])
        payment_id += 1
    
    with open('data/payments.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['payment_id', 'order_id', 'amount', 'method', 'status'])
        writer.writerows(payments)
    print(f"Generated {len(payments)} payments in data/payments.csv")

if __name__ == "__main__":
    print("Generating synthetic e-commerce data...")
    print("-" * 50)
    generate_users(100)
    generate_products(50)
    generate_orders(200, 100)
    generate_order_items(400, 200, 50)
    generate_payments(200)
    print("-" * 50)
    print("Data generation complete!")

