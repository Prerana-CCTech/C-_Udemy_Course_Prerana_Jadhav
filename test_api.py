#!/usr/bin/env python3
"""
Simple script to test the Django REST API endpoints
Make sure the server is running: python manage.py runserver
"""

import requests
import json
from datetime import date

BASE_URL = "http://localhost:8000/api"

def print_response(response, title):
    """Pretty print API responses"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print('='*60)
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response:\n{json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")

def test_products():
    """Test Product CRUD operations"""
    print("\n\n" + "="*60)
    print("  TESTING PRODUCTS API")
    print("="*60)

    # CREATE
    print("\n1. Creating a new product...")
    product_data = {
        "name": "Test Laptop",
        "description": "High-performance test laptop",
        "price": 1299.99,
        "quantity": 25,
        "category": "Electronics"
    }
    response = requests.post(f"{BASE_URL}/products/", json=product_data)
    print_response(response, "CREATE Product")

    if response.status_code == 201:
        product_id = response.json()['data']['id']

        # READ (List)
        print("\n2. Listing all products...")
        response = requests.get(f"{BASE_URL}/products/")
        print_response(response, "LIST Products")

        # READ (Detail)
        print("\n3. Getting product details...")
        response = requests.get(f"{BASE_URL}/products/{product_id}/")
        print_response(response, "GET Product Detail")

        # UPDATE
        print("\n4. Updating the product...")
        update_data = {
            "name": "Updated Test Laptop",
            "description": "Updated high-performance laptop",
            "price": 1399.99,
            "quantity": 20,
            "category": "Electronics"
        }
        response = requests.put(f"{BASE_URL}/products/{product_id}/", json=update_data)
        print_response(response, "UPDATE Product")

        # PARTIAL UPDATE
        print("\n5. Partially updating the product...")
        patch_data = {"quantity": 15}
        response = requests.patch(f"{BASE_URL}/products/{product_id}/", json=patch_data)
        print_response(response, "PARTIAL UPDATE Product")

        # FILTER BY CATEGORY
        print("\n6. Filtering by category...")
        response = requests.get(f"{BASE_URL}/products/by_category/?category=Electronics")
        print_response(response, "FILTER Products by Category")

        # DELETE
        print("\n7. Deleting the product...")
        response = requests.delete(f"{BASE_URL}/products/{product_id}/")
        print_response(response, "DELETE Product")

def test_weather():
    """Test Weather API with third-party integration"""
    print("\n\n" + "="*60)
    print("  TESTING WEATHER API (Third-Party Integration)")
    print("="*60)

    # Fetch weather from OpenWeatherMap API
    print("\n1. Fetching weather for London...")
    response = requests.get(f"{BASE_URL}/weather/fetch_weather/?city=London")
    print_response(response, "FETCH Weather (Third-Party API)")

    print("\n2. Fetching weather for New York...")
    response = requests.get(f"{BASE_URL}/weather/fetch_weather/?city=New York")
    print_response(response, "FETCH Weather for New York")

    # List all weather records
    print("\n3. Listing all weather records...")
    response = requests.get(f"{BASE_URL}/weather/")
    print_response(response, "LIST Weather Records")

def test_sales():
    """Test Sales Records"""
    print("\n\n" + "="*60)
    print("  TESTING SALES API")
    print("="*60)

    # First, create a product to sell
    product_data = {
        "name": "Sales Test Product",
        "description": "Product for testing sales",
        "price": 99.99,
        "quantity": 100,
        "category": "Test"
    }
    response = requests.post(f"{BASE_URL}/products/", json=product_data)

    if response.status_code == 201:
        product_id = response.json()['data']['id']

        # CREATE Sales Record
        print("\n1. Creating a sales record...")
        sales_data = {
            "product": product_id,
            "quantity_sold": 5,
            "sale_price": 99.99,
            "sale_date": str(date.today())
        }
        response = requests.post(f"{BASE_URL}/sales/", json=sales_data)
        print_response(response, "CREATE Sales Record")

        # LIST Sales Records
        print("\n2. Listing all sales records...")
        response = requests.get(f"{BASE_URL}/sales/")
        print_response(response, "LIST Sales Records")

def test_analytics():
    """Test Analytics Endpoints for Data Visualization"""
    print("\n\n" + "="*60)
    print("  TESTING ANALYTICS API (Data Visualization)")
    print("="*60)

    # Dashboard Stats
    print("\n1. Getting dashboard statistics...")
    response = requests.get(f"{BASE_URL}/analytics/dashboard/")
    print_response(response, "Dashboard Statistics")

    # Sales Analytics
    print("\n2. Getting sales analytics for charts...")
    response = requests.get(f"{BASE_URL}/analytics/sales/")
    print_response(response, "Sales Analytics Data")

def main():
    """Run all API tests"""
    print("\n")
    print("*" * 60)
    print("*  Django CRUD API Test Suite")
    print("*  Make sure the server is running on http://localhost:8000")
    print("*" * 60)

    try:
        # Test server connectivity
        response = requests.get(BASE_URL, timeout=5)
        print("\n✓ Server is running and accessible")
    except requests.exceptions.ConnectionError:
        print("\n✗ Error: Could not connect to server")
        print("  Please start the server with: python manage.py runserver")
        return

    # Run all tests
    test_products()
    test_weather()
    test_sales()
    test_analytics()

    print("\n\n" + "="*60)
    print("  ALL TESTS COMPLETED")
    print("="*60)
    print("\nYou can now:")
    print("1. Visit http://localhost:8000/ for the dashboard")
    print("2. Visit http://localhost:8000/api/ for the API browser")
    print("3. Visit http://localhost:8000/admin/ for the admin panel")
    print("\n")

if __name__ == "__main__":
    main()
