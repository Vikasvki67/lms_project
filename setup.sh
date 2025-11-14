#!/bin/bash
# Quick Setup Script for LMS Django Project

echo ""
echo "================================"
echo "LMS Django Project Setup"
echo "================================"
echo ""

# Check if Python is installed
if ! command -v python &> /dev/null; then
    echo "Error: Python is not installed"
    exit 1
fi

echo "[1/5] Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "[2/5] Creating database migrations..."
python manage.py migrate

echo ""
echo "[3/5] Creating courses app migrations..."
python manage.py makemigrations courses

echo ""
echo "[4/5] Applying courses migrations..."
python manage.py migrate courses

echo ""
echo "[5/5] Populating database with sample courses..."
python manage.py shell < populate_db.py

echo ""
echo "================================"
echo "Setup Complete!"
echo "================================"
echo ""
echo "Next steps:"
echo "1. Create a superuser:"
echo "   python manage.py createsuperuser"
echo ""
echo "2. Run the development server:"
echo "   python manage.py runserver"
echo ""
echo "3. Access the application:"
echo "   http://127.0.0.1:8000/"
echo ""
echo "4. Access the admin panel:"
echo "   http://127.0.0.1:8000/admin/"
echo ""
