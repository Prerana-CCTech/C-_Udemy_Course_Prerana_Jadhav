"""
Script to populate the database with sample data
Run with: python manage.py shell < sample_data.py
Or: python sample_data.py (after adding Django setup)
"""

import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from api.models import Product, SalesRecord
from datetime import date, timedelta
from decimal import Decimal

def create_sample_data():
    print("Creating sample products...")

    # Create sample products
    products_data = [
        {
            "name": "Laptop Pro 15",
            "description": "High-performance laptop with 16GB RAM and 512GB SSD",
            "price": Decimal("999.99"),
            "quantity": 50,
            "category": "Electronics"
        },
        {
            "name": "Wireless Mouse",
            "description": "Ergonomic wireless mouse with precision tracking",
            "price": Decimal("29.99"),
            "quantity": 200,
            "category": "Electronics"
        },
        {
            "name": "Mechanical Keyboard",
            "description": "RGB mechanical keyboard with blue switches",
            "price": Decimal("79.99"),
            "quantity": 150,
            "category": "Electronics"
        },
        {
            "name": "4K Monitor 27\"",
            "description": "Ultra HD 27-inch monitor with HDR support",
            "price": Decimal("399.99"),
            "quantity": 75,
            "category": "Electronics"
        },
        {
            "name": "Office Chair",
            "description": "Ergonomic office chair with lumbar support",
            "price": Decimal("249.99"),
            "quantity": 30,
            "category": "Furniture"
        },
        {
            "name": "Standing Desk",
            "description": "Adjustable height standing desk",
            "price": Decimal("449.99"),
            "quantity": 25,
            "category": "Furniture"
        },
        {
            "name": "USB-C Hub",
            "description": "7-in-1 USB-C hub with HDMI and ethernet",
            "price": Decimal("49.99"),
            "quantity": 100,
            "category": "Electronics"
        },
        {
            "name": "Webcam HD",
            "description": "1080p HD webcam with built-in microphone",
            "price": Decimal("69.99"),
            "quantity": 80,
            "category": "Electronics"
        },
    ]

    products = []
    for product_data in products_data:
        product, created = Product.objects.get_or_create(
            name=product_data["name"],
            defaults=product_data
        )
        products.append(product)
        if created:
            print(f"  ✓ Created: {product.name}")
        else:
            print(f"  - Already exists: {product.name}")

    print(f"\nTotal products: {Product.objects.count()}")

    # Create sample sales records
    print("\nCreating sample sales records...")
    today = date.today()
    sales_created = 0

    for i in range(30):  # Last 30 days
        sale_date = today - timedelta(days=i)

        # Create sales for random products each day
        for idx, product in enumerate(products):
            # Vary sales patterns
            if idx < 5 or i % 2 == 0:  # Some products sell more frequently
                quantity = 3 + (i % 7)  # Quantity varies between 3 and 9

                # Check if this exact sale already exists
                existing = SalesRecord.objects.filter(
                    product=product,
                    sale_date=sale_date,
                    quantity_sold=quantity
                ).first()

                if not existing:
                    SalesRecord.objects.create(
                        product=product,
                        quantity_sold=quantity,
                        sale_price=product.price,
                        sale_date=sale_date
                    )
                    sales_created += 1

    print(f"  ✓ Created {sales_created} new sales records")
    print(f"\nTotal sales records: {SalesRecord.objects.count()}")

    # Display summary
    print("\n" + "="*50)
    print("Sample Data Summary")
    print("="*50)
    print(f"Products: {Product.objects.count()}")
    print(f"Sales Records: {SalesRecord.objects.count()}")

    # Calculate total revenue
    from django.db.models import Sum
    total_revenue = SalesRecord.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    print(f"Total Revenue: ${total_revenue:.2f}")

    print("\n✓ Sample data creation complete!")
    print("\nYou can now:")
    print("1. Visit http://localhost:8000/ to see the dashboard")
    print("2. Visit http://localhost:8000/api/ to explore the API")
    print("3. Visit http://localhost:8000/admin/ to manage data")

if __name__ == '__main__':
    create_sample_data()
