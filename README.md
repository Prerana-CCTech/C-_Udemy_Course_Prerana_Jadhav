# Django CRUD API with PostgreSQL and Data Visualization

A complete Django web application featuring CRUD operations, third-party API integration (OpenWeatherMap), and interactive data visualization dashboards.

## Features

### 1. CRUD Operations (REST APIs)
- **Product Management**: Full CRUD operations for products
  - Create, Read, Update, Delete products
  - Filter products by category
  - Automatic timestamps

### 2. Third-Party API Integration
- **OpenWeatherMap API Integration**: Fetch and store weather data
  - Real-time weather data retrieval
  - Historical weather data storage
  - City-based weather lookup

### 3. Data Visualization
- **Interactive Dashboard**: Beautiful charts and analytics
  - Sales by product (Bar chart)
  - Sales trend over time (Line chart)
  - Category-wise sales (Doughnut chart)
  - Top 5 selling products (Horizontal bar chart)
  - Real-time statistics cards

## Tech Stack

- **Backend**: Django 4.2.7, Django REST Framework 3.14.0
- **Database**: PostgreSQL (compatible with Supabase)
- **Frontend**: Chart.js 4.4.0, HTML5, CSS3, JavaScript
- **Third-party APIs**: OpenWeatherMap API

## Project Structure

```
├── config/                 # Django project settings
│   ├── settings.py        # Main settings file
│   ├── urls.py           # Root URL configuration
│   ├── wsgi.py           # WSGI configuration
│   └── asgi.py           # ASGI configuration
├── api/                   # Main application
│   ├── models.py         # Database models (Product, WeatherData, SalesRecord)
│   ├── serializers.py    # DRF serializers
│   ├── views.py          # API views and endpoints
│   ├── urls.py           # API URL routing
│   └── admin.py          # Django admin configuration
├── templates/            # HTML templates
│   ├── base.html        # Base template
│   └── dashboard.html   # Dashboard with charts
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
├── .env.example        # Environment variables template
└── README.md           # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- PostgreSQL 12 or higher (or Supabase account)
- pip (Python package manager)

### Step 1: Clone the repository
```bash
# If you have this in a git repo
git clone <your-repo-url>
cd <project-directory>
```

### Step 2: Create a virtual environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### Step 3: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set up environment variables
```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your configuration
# For local PostgreSQL:
DB_NAME=django_crud_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

# For Supabase:
# DB_HOST=db.xxxxxx.supabase.co
# DB_NAME=postgres
# DB_USER=postgres
# DB_PASSWORD=your_supabase_password

# Get your OpenWeatherMap API key from: https://openweathermap.org/api
OPENWEATHER_API_KEY=your_api_key_here

# Generate a secret key for Django
SECRET_KEY=your-secret-key-here
```

### Step 5: Create PostgreSQL database

#### Option A: Local PostgreSQL
```bash
# Login to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE django_crud_db;

# Exit
\q
```

#### Option B: Supabase
1. Sign up at https://supabase.com
2. Create a new project
3. Get connection details from Project Settings > Database
4. Use the connection details in your .env file

### Step 6: Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create superuser
```bash
python manage.py createsuperuser
# Follow the prompts to create an admin account
```

### Step 8: Create static files directory
```bash
mkdir -p static staticfiles
```

### Step 9: Run the development server
```bash
python manage.py runserver
```

The application will be available at:
- **Dashboard**: http://localhost:8000/
- **API Root**: http://localhost:8000/api/
- **Admin Panel**: http://localhost:8000/admin/

## API Endpoints

### Product Endpoints
```
GET    /api/products/                     - List all products
POST   /api/products/                     - Create a new product
GET    /api/products/{id}/                - Retrieve a product
PUT    /api/products/{id}/                - Update a product
PATCH  /api/products/{id}/                - Partial update
DELETE /api/products/{id}/                - Delete a product
GET    /api/products/by_category/?category=Electronics - Filter by category
```

### Weather Data Endpoints
```
GET    /api/weather/                      - List all weather records
POST   /api/weather/                      - Create weather record
GET    /api/weather/{id}/                 - Retrieve weather record
GET    /api/weather/fetch_weather/?city=London - Fetch from API and store
```

### Sales Record Endpoints
```
GET    /api/sales/                        - List all sales records
POST   /api/sales/                        - Create a sales record
GET    /api/sales/{id}/                   - Retrieve a sales record
PUT    /api/sales/{id}/                   - Update a sales record
DELETE /api/sales/{id}/                   - Delete a sales record
```

### Analytics Endpoints
```
GET    /api/analytics/sales/              - Sales analytics data (for charts)
GET    /api/analytics/dashboard/          - Dashboard statistics
```

## API Usage Examples

### Create a Product
```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": 999.99,
    "quantity": 50,
    "category": "Electronics"
  }'
```

### Fetch Weather Data
```bash
curl http://localhost:8000/api/weather/fetch_weather/?city=London
```

### Create a Sales Record
```bash
curl -X POST http://localhost:8000/api/sales/ \
  -H "Content-Type: application/json" \
  -d '{
    "product": 1,
    "quantity_sold": 5,
    "sale_price": 999.99,
    "sale_date": "2025-11-02"
  }'
```

## Sample Data Setup

To populate the database with sample data for testing the dashboard:

```bash
# Access Django shell
python manage.py shell
```

```python
from api.models import Product, SalesRecord
from datetime import date, timedelta
from decimal import Decimal

# Create sample products
products = [
    Product.objects.create(name="Laptop", description="High-performance laptop", price=999.99, quantity=50, category="Electronics"),
    Product.objects.create(name="Mouse", description="Wireless mouse", price=29.99, quantity=200, category="Electronics"),
    Product.objects.create(name="Keyboard", description="Mechanical keyboard", price=79.99, quantity=150, category="Electronics"),
    Product.objects.create(name="Monitor", description="27-inch 4K monitor", price=399.99, quantity=75, category="Electronics"),
    Product.objects.create(name="Chair", description="Ergonomic office chair", price=249.99, quantity=30, category="Furniture"),
]

# Create sample sales records
today = date.today()
for i in range(30):
    sale_date = today - timedelta(days=i)
    for product in products[:3]:
        SalesRecord.objects.create(
            product=product,
            quantity_sold=5 + (i % 10),
            sale_price=product.price,
            sale_date=sale_date
        )

print("Sample data created successfully!")
```

## Configuration

### Database Settings
Edit `config/settings.py` to modify database configuration:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DB_NAME'),
        'USER': config('DB_USER'),
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': config('DB_HOST'),
        'PORT': config('DB_PORT'),
    }
}
```

### API Keys
Get your free OpenWeatherMap API key:
1. Sign up at https://openweathermap.org/api
2. Subscribe to the free tier
3. Copy your API key to `.env` file

## Features Demonstration

### 1. CRUD Operations
- Navigate to http://localhost:8000/api/products/
- Use the browsable API to create, read, update, and delete products
- Test all REST endpoints using the interactive UI

### 2. Third-Party API Integration
- Visit http://localhost:8000/api/weather/fetch_weather/?city=London
- Weather data will be fetched from OpenWeatherMap and stored
- View stored data at http://localhost:8000/api/weather/

### 3. Data Visualization
- Navigate to http://localhost:8000/
- View interactive charts and statistics
- Charts update automatically based on database data

## Admin Panel

Access the Django admin panel at http://localhost:8000/admin/

Features:
- Manage products, weather data, and sales records
- Search and filter functionality
- Bulk operations
- Data export capabilities

## Security Considerations

For production deployment:
1. Set `DEBUG=False` in `.env`
2. Use a strong `SECRET_KEY`
3. Configure `ALLOWED_HOSTS` properly
4. Use environment variables for all sensitive data
5. Enable HTTPS
6. Set up proper CORS policies
7. Use PostgreSQL SSL connections

## Troubleshooting

### Database Connection Issues
```bash
# Test PostgreSQL connection
psql -h localhost -U postgres -d django_crud_db
```

### Migration Issues
```bash
# Reset migrations (careful: this deletes data)
python manage.py migrate api zero
python manage.py migrate
```

### Static Files Issues
```bash
# Collect static files
python manage.py collectstatic --noinput
```

## Technologies & Dependencies

- **Django**: Web framework
- **Django REST Framework**: REST API framework
- **psycopg2-binary**: PostgreSQL adapter
- **python-decouple**: Environment variable management
- **requests**: HTTP library for API calls
- **django-cors-headers**: CORS handling
- **Chart.js**: Data visualization library

## Assignment Requirements Met

✅ **CRUD Functionality**: Full REST API with Create, Read, Update, Delete operations for Products and Sales
✅ **Third-Party API Integration**: OpenWeatherMap API integration with data fetching and storage
✅ **Data Visualization**: Interactive dashboard with multiple chart types (Bar, Line, Doughnut) using Chart.js
✅ **PostgreSQL Database**: Fully configured with Supabase compatibility
✅ **REST APIs**: Complete RESTful API with proper HTTP methods and status codes

## License

This project is created for educational purposes.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review Django documentation: https://docs.djangoproject.com/
3. Review DRF documentation: https://www.django-rest-framework.org/

## Author

Created as a demonstration project for Django CRUD operations with PostgreSQL and data visualization.
