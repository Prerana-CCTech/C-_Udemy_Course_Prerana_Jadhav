#!/bin/bash

# Django CRUD Application Setup Script
echo "===== Django CRUD Application Setup ====="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "Step 1: Creating virtual environment..."
python3 -m venv venv

echo "Step 2: Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

echo "Step 3: Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "Step 4: Setting up environment variables..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo ".env file created. Please edit it with your database credentials and API keys."
else
    echo ".env file already exists. Skipping..."
fi

echo "Step 5: Creating static directories..."
mkdir -p static staticfiles

echo "Step 6: Running migrations..."
python manage.py makemigrations
python manage.py migrate

echo "Step 7: Creating superuser..."
echo "Please create an admin account:"
python manage.py createsuperuser

echo ""
echo "===== Setup Complete! ====="
echo ""
echo "Next steps:"
echo "1. Edit .env file with your database credentials"
echo "2. Add your OpenWeatherMap API key to .env"
echo "3. Run: python manage.py runserver"
echo "4. Visit: http://localhost:8000"
echo ""
echo "Useful commands:"
echo "- Dashboard: http://localhost:8000/"
echo "- API Root: http://localhost:8000/api/"
echo "- Admin Panel: http://localhost:8000/admin/"
echo ""
