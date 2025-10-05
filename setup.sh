#!/bin/bash

# Healthcare Backend Setup Script
echo "========================================="
echo "Healthcare Backend Setup"
echo "========================================="

# Check if Python is installed
if ! command -v python &> /dev/null; then
    echo "Error: Python is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check if pip is installed
if ! command -v pip &> /dev/null; then
    echo "Error: pip is not installed. Please install pip first."
    exit 1
fi

echo "✓ Python and pip are available"

# Create virtual environment if it doesn't exist
if [ ! -d "healthcare_env" ]; then
    echo "Creating virtual environment..."
    python -m venv healthcare_env
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source healthcare_env/Scripts/activate
else
    source healthcare_env/bin/activate
fi
echo "✓ Virtual environment activated"

# Install requirements
echo "Installing Python packages..."
pip install -r requirements.txt
echo "✓ Python packages installed"

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "Warning: .env file not found. Please create one with your database settings."
    echo "You can copy from .env.example if available."
else
    echo "✓ .env file found"
fi

# Run Django setup
echo "Running Django migrations..."
python manage.py makemigrations
python manage.py migrate
echo "✓ Database migrations completed"

# Collect static files (for production)
echo "Collecting static files..."
python manage.py collectstatic --noinput
echo "✓ Static files collected"

echo ""
echo "========================================="
echo "Setup completed successfully!"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. Make sure PostgreSQL is running"
echo "2. Update .env file with your database credentials"
echo "3. Create a superuser: python manage.py createsuperuser"
echo "4. Start the server: python manage.py runserver"
echo ""
echo "The API will be available at: http://localhost:8000/"
echo "Admin panel will be available at: http://localhost:8000/admin/"
echo ""