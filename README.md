# IPO Information Portal

A complete web application for tracking and managing IPO information with both a REST API and a Bootstrap-based frontend.

## Features

### Public Interface
- Home Page: List all IPOs (Upcoming, Ongoing, Listed)
- IPO Detail Page: Show complete IPO data
- Download PDFs: Buttons for RHP and DRHP
- Search & Filter: By status or company name

### Admin Panel
- Login required
- CRUD operations (Create, Read, Update, Delete IPOs)
- Upload PDFs (RHP, DRHP)
- Manage company logos and IPO fields

### REST API Endpoints
- `/api/ipo/` → List all IPOs (with filtering, search & sorting)
- `/api/ipo/<id>/` → IPO details
- `/api/stats/` → IPO statistics

## Tech Stack
- Backend: Python 3.12.3, Django 5.0.6, Django REST Framework 3.15.1
- Frontend: HTML, CSS, JavaScript, Bootstrap 5 (CDN)
- Database: SQLite (for development), PostgreSQL (for production)
- Storage: Media for PDFs and logos

## Installation

1. Clone the repository
2. Navigate to the backend directory:
   ```
   cd backend
   ```
3. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
5. Run migrations:
   ```
   python manage.py migrate
   ```
6. Create a superuser:
   ```
   python manage.py createsuperuser
   ```
   Or use the default admin user (username: admin, password: admin123)
7. Populate sample data (optional):
   ```
   python manage.py populate_sample_data
   ```
8. Run the development server:
   ```
   python manage.py runserver
   ```

## Project Structure
```
.
├── backend/
│   ├── ipo_app/
│   │   ├── management/
│   │   │   └── commands/
│   │   │       └── populate_sample_data.py
│   │   ├── migrations/
│   │   ├── templates/
│   │   │   └── ipo_app/
│   │   │       ├── base.html
│   │   │       ├── home.html
│   │   │       └── detail.html
│   │   ├── admin.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── ipo_portal/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── manage.py
│   ├── requirements.txt
│   └── README.md
└── frontend/
    └── static/
        └── css/
            └── style.css
```

## Database Schema

### IPO Model
- company_name (CharField)
- logo (ImageField)
- price_band (CharField)
- open_date (DateField)
- close_date (DateField)
- issue_size (CharField)
- issue_type (CharField)
- listing_date (DateField, nullable)
- status (CharField with choices)
- ipo_price (FloatField, nullable)
- listing_price (FloatField, nullable)
- current_market_price (FloatField, nullable)
- rhp_pdf (FileField, nullable)
- drhp_pdf (FileField, nullable)

### Calculated Properties
- listing_gain: ((listing_price - ipo_price) / ipo_price) * 100
- current_return: ((current_market_price - ipo_price) / ipo_price) * 100

## API Endpoints

### List IPOs
```
GET /api/ipo/
```
Query Parameters:
- search: Search by company name or issue type
- status: Filter by status (upcoming, ongoing, listed)
- ordering: Sort by open_date, close_date, or listing_date

### IPO Detail
```
GET /api/ipo/<id>/
PUT /api/ipo/<id>/  (Update)
DELETE /api/ipo/<id>/  (Delete)
```

### Create IPO
```
POST /api/ipo/
```

### Statistics
```
GET /api/stats/
```

## Usage

1. Access the web interface at `http://127.0.0.1:8000/`
2. Access the admin panel at `http://127.0.0.1:8000/admin/`
3. Access the API endpoints at `http://127.0.0.1:8000/api/`

## Deployment

For production deployment with PostgreSQL:

1. Update the database settings in `backend/ipo_portal/settings.py`:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'your_db_name',
           'USER': 'your_db_user',
           'PASSWORD': 'your_db_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

2. Run migrations:
   ```
   python manage.py migrate
   ```

3. Collect static files:
   ```
   python manage.py collectstatic
   ```

4. Create a superuser:
   ```
   python manage.py createsuperuser
   ```

5. Deploy using your preferred method (Docker, nginx, etc.)

## Testing

Run the development server:
```
python manage.py runserver
```

Test the API endpoints:
```
curl http://127.0.0.1:8000/api/ipo/
```