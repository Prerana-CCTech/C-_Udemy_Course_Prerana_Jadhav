# Quick Start Guide

Get your Django CRUD application running in 5 minutes!

## Prerequisites
- Python 3.8+
- PostgreSQL (or Supabase account)
- 5 minutes of your time

## Fast Setup (5 Steps)

### 1. Install Dependencies
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
cp .env.example .env
# Edit .env with your database credentials
```

**Minimum required in .env:**
```env
DB_NAME=django_crud_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
SECRET_KEY=any-random-string-here
OPENWEATHER_API_KEY=get-from-openweathermap.org
```

### 3. Setup Database
```bash
# Create PostgreSQL database
createdb django_crud_db

# Or use psql:
# psql -U postgres -c "CREATE DATABASE django_crud_db;"
```

### 4. Run Migrations
```bash
python manage.py migrate
python manage.py createsuperuser
```

### 5. Start Server
```bash
python manage.py runserver
```

Visit: http://localhost:8000

## Add Sample Data (Optional)

```bash
python sample_data.py
```

This creates 8 products and 150+ sales records for the dashboard.

## What You Get

### 1. REST APIs (CRUD)
- Products: `/api/products/`
- Sales: `/api/sales/`
- Weather: `/api/weather/`

### 2. Third-Party API
- Fetch weather: `/api/weather/fetch_weather/?city=London`

### 3. Data Visualization
- Dashboard: http://localhost:8000/
- 4 interactive charts
- Real-time statistics

### 4. Admin Panel
- URL: http://localhost:8000/admin/
- Manage all data with Django admin

## Test the APIs

### Create a Product
```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test Laptop",
    "description": "A test product",
    "price": 999.99,
    "quantity": 10,
    "category": "Electronics"
  }'
```

### Fetch Weather
```bash
curl http://localhost:8000/api/weather/fetch_weather/?city=London
```

### View Analytics
```bash
curl http://localhost:8000/api/analytics/sales/
```

## Using Supabase Instead of Local PostgreSQL

1. Create a project at https://supabase.com
2. Get your database credentials from Project Settings > Database
3. Update `.env`:
```env
DB_HOST=db.xxxxx.supabase.co
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=your_supabase_password
DB_PORT=5432
```

## Troubleshooting

### "No module named 'psycopg2'"
```bash
pip install psycopg2-binary
```

### "FATAL: database does not exist"
```bash
createdb django_crud_db
```

### "django.db.utils.OperationalError"
Check your database credentials in `.env`

### Dashboard shows no data
Run the sample data script:
```bash
python sample_data.py
```

## Project Structure Overview

```
├── config/          # Django settings
├── api/            # Main app (models, views, APIs)
├── templates/      # HTML templates
├── manage.py       # Django CLI
├── requirements.txt
└── .env           # Your configuration
```

## Next Steps

1. Explore the API at http://localhost:8000/api/
2. View the dashboard at http://localhost:8000/
3. Check the admin panel at http://localhost:8000/admin/
4. Read API_DOCUMENTATION.md for detailed API docs
5. Read README.md for comprehensive guide

## Get Your OpenWeatherMap API Key

1. Go to https://openweathermap.org/api
2. Sign up for free account
3. Navigate to API keys section
4. Copy your key to `.env` file

Free tier includes:
- 60 calls/minute
- 1,000,000 calls/month
- Current weather data

## Making it Production Ready

1. Set `DEBUG=False` in `.env`
2. Change `SECRET_KEY` to a strong random string
3. Configure `ALLOWED_HOSTS` in `settings.py`
4. Use environment variables for all secrets
5. Enable HTTPS
6. Set up proper database backups
7. Use a production server (Gunicorn, uWSGI)
8. Configure CORS properly

## Support

- Django Docs: https://docs.djangoproject.com/
- DRF Docs: https://www.django-rest-framework.org/
- PostgreSQL Docs: https://www.postgresql.org/docs/

Happy coding!
