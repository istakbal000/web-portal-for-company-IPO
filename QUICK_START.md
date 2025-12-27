# IPO Portal - Quick Start Guide

## Initial Setup
1. Navigate to the backend directory:
   ```
   cd backend
   ```

2. Activate the virtual environment:
   ```
   venv\Scripts\activate
   ```

3. Install dependencies (if not already installed):
   ```
   pip install -r requirements.txt
   ```

4. Run migrations (if not already done):
   ```
   python manage.py migrate
   ```

## Running the Application

1. Start the development server:
   ```
   python manage.py runserver
   ```

2. Access the application:
   - Web Interface: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/
   - API Endpoints: http://127.0.0.1:8000/api/

## Admin Access
- Username: admin
- Password: admin123

## Sample Data
To populate the database with sample data:
```
python manage.py populate_sample_data
```

## API Endpoints
- GET /api/ipo/ - List all IPOs
- GET /api/ipo/<id>/ - Get IPO details
- POST /api/ipo/ - Create a new IPO
- PUT /api/ipo/<id>/ - Update an IPO
- DELETE /api/ipo/<id>/ - Delete an IPO
- GET /api/stats/ - Get IPO statistics

## Stopping the Server
Press Ctrl+C in the terminal where the server is running.