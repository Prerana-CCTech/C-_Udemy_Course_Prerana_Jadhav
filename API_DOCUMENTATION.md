# API Documentation

## Base URL
```
http://localhost:8000/api/
```

## Authentication
This demo application does not require authentication. For production, implement JWT or Token-based authentication.

---

## Products API

### List all products
**GET** `/api/products/`

**Response:**
```json
{
  "count": 8,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Laptop Pro 15",
      "description": "High-performance laptop",
      "price": "999.99",
      "quantity": 50,
      "category": "Electronics",
      "created_at": "2025-11-02T10:30:00Z",
      "updated_at": "2025-11-02T10:30:00Z"
    }
  ]
}
```

### Create a product
**POST** `/api/products/`

**Request Body:**
```json
{
  "name": "Laptop Pro 15",
  "description": "High-performance laptop",
  "price": 999.99,
  "quantity": 50,
  "category": "Electronics"
}
```

**Response:** `201 Created`
```json
{
  "message": "Product created successfully",
  "data": {
    "id": 1,
    "name": "Laptop Pro 15",
    "description": "High-performance laptop",
    "price": "999.99",
    "quantity": 50,
    "category": "Electronics",
    "created_at": "2025-11-02T10:30:00Z",
    "updated_at": "2025-11-02T10:30:00Z"
  }
}
```

### Retrieve a product
**GET** `/api/products/{id}/`

**Response:**
```json
{
  "id": 1,
  "name": "Laptop Pro 15",
  "description": "High-performance laptop",
  "price": "999.99",
  "quantity": 50,
  "category": "Electronics",
  "created_at": "2025-11-02T10:30:00Z",
  "updated_at": "2025-11-02T10:30:00Z"
}
```

### Update a product
**PUT** `/api/products/{id}/`

**Request Body:**
```json
{
  "name": "Laptop Pro 15 Updated",
  "description": "High-performance laptop with updated specs",
  "price": 1099.99,
  "quantity": 45,
  "category": "Electronics"
}
```

**Response:**
```json
{
  "message": "Product updated successfully",
  "data": {
    "id": 1,
    "name": "Laptop Pro 15 Updated",
    "description": "High-performance laptop with updated specs",
    "price": "1099.99",
    "quantity": 45,
    "category": "Electronics",
    "created_at": "2025-11-02T10:30:00Z",
    "updated_at": "2025-11-02T11:45:00Z"
  }
}
```

### Partial update
**PATCH** `/api/products/{id}/`

**Request Body:**
```json
{
  "quantity": 40
}
```

### Delete a product
**DELETE** `/api/products/{id}/`

**Response:** `204 No Content`
```json
{
  "message": "Product deleted successfully"
}
```

### Filter by category
**GET** `/api/products/by_category/?category=Electronics`

---

## Weather Data API

### List all weather records
**GET** `/api/weather/`

**Response:**
```json
{
  "count": 5,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "city": "London",
      "temperature": 15.5,
      "feels_like": 14.2,
      "humidity": 72,
      "pressure": 1013,
      "weather_description": "partly cloudy",
      "wind_speed": 5.2,
      "country": "GB",
      "fetched_at": "2025-11-02T10:30:00Z"
    }
  ]
}
```

### Fetch weather from API
**GET** `/api/weather/fetch_weather/?city=London`

**Description:** Fetches current weather data from OpenWeatherMap API and stores it in the database.

**Response:** `201 Created`
```json
{
  "message": "Weather data fetched and stored successfully",
  "data": {
    "id": 1,
    "city": "London",
    "temperature": 15.5,
    "feels_like": 14.2,
    "humidity": 72,
    "pressure": 1013,
    "weather_description": "partly cloudy",
    "wind_speed": 5.2,
    "country": "GB",
    "fetched_at": "2025-11-02T10:30:00Z"
  }
}
```

---

## Sales Records API

### List all sales records
**GET** `/api/sales/`

**Response:**
```json
{
  "count": 150,
  "next": "http://localhost:8000/api/sales/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "product": 1,
      "product_name": "Laptop Pro 15",
      "product_category": "Electronics",
      "quantity_sold": 5,
      "sale_price": "999.99",
      "total_amount": "4999.95",
      "sale_date": "2025-11-02",
      "created_at": "2025-11-02T10:30:00Z"
    }
  ]
}
```

### Create a sales record
**POST** `/api/sales/`

**Request Body:**
```json
{
  "product": 1,
  "quantity_sold": 5,
  "sale_price": 999.99,
  "sale_date": "2025-11-02"
}
```

**Response:** `201 Created`
```json
{
  "message": "Sales record created successfully",
  "data": {
    "id": 1,
    "product": 1,
    "product_name": "Laptop Pro 15",
    "product_category": "Electronics",
    "quantity_sold": 5,
    "sale_price": "999.99",
    "total_amount": "4999.95",
    "sale_date": "2025-11-02",
    "created_at": "2025-11-02T10:30:00Z"
  }
}
```

**Note:** `total_amount` is automatically calculated as `quantity_sold * sale_price`.

### Retrieve a sales record
**GET** `/api/sales/{id}/`

### Update a sales record
**PUT** `/api/sales/{id}/`

### Delete a sales record
**DELETE** `/api/sales/{id}/`

---

## Analytics API

### Sales Analytics
**GET** `/api/analytics/sales/`

**Description:** Returns comprehensive sales data for visualization.

**Response:**
```json
{
  "sales_by_product": [
    {
      "product__name": "Laptop Pro 15",
      "product__category": "Electronics",
      "total_quantity": 150,
      "total_revenue": "149998.50",
      "avg_price": "999.99"
    }
  ],
  "sales_trend": [
    {
      "sale_date": "2025-10-03",
      "daily_sales": "5999.94",
      "daily_quantity": 6
    }
  ],
  "category_sales": [
    {
      "product__category": "Electronics",
      "total_sales": "450000.00",
      "total_quantity": 1200
    }
  ],
  "top_products": [
    {
      "product__name": "Laptop Pro 15",
      "total_quantity": 150
    }
  ]
}
```

### Dashboard Statistics
**GET** `/api/analytics/dashboard/`

**Description:** Returns summary statistics for dashboard cards.

**Response:**
```json
{
  "total_products": 8,
  "total_sales_records": 150,
  "total_revenue": 450000.00,
  "total_items_sold": 1200
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Validation error message"
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

### 500 Internal Server Error
```json
{
  "error": "Error description"
}
```

---

## Testing with cURL

### Create a product
```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test Product",
    "description": "Test Description",
    "price": 99.99,
    "quantity": 10,
    "category": "Test"
  }'
```

### Get all products
```bash
curl http://localhost:8000/api/products/
```

### Update a product
```bash
curl -X PUT http://localhost:8000/api/products/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Product",
    "description": "Updated Description",
    "price": 149.99,
    "quantity": 15,
    "category": "Test"
  }'
```

### Delete a product
```bash
curl -X DELETE http://localhost:8000/api/products/1/
```

### Fetch weather data
```bash
curl http://localhost:8000/api/weather/fetch_weather/?city=Paris
```

---

## Testing with Python requests

```python
import requests

BASE_URL = "http://localhost:8000/api"

# Create a product
response = requests.post(
    f"{BASE_URL}/products/",
    json={
        "name": "Python Test Product",
        "description": "Created via Python",
        "price": 199.99,
        "quantity": 25,
        "category": "Software"
    }
)
print(response.json())

# Get all products
response = requests.get(f"{BASE_URL}/products/")
print(response.json())

# Fetch weather
response = requests.get(f"{BASE_URL}/weather/fetch_weather/?city=Tokyo")
print(response.json())
```

---

## Rate Limiting
Currently not implemented. Consider adding rate limiting for production using `django-ratelimit`.

## Pagination
Default page size: 10 items per page
Use `?page=2` to navigate to next page.
