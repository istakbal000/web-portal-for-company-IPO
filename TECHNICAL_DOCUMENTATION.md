# IPO Web Application - Technical Documentation

## Overview
This Django-based web application manages IPO (Initial Public Offering) data, user authentication, and dashboards for both admin and public users. The backend uses PostgreSQL for data storage and Django REST Framework for API endpoints.

## Technologies Used
- Python 3.13
- Django 5.x
- Django REST Framework
- PostgreSQL
- Pillow (for image fields)
- django-filter

## Project Structure
- `backend/ipo_app/` - Main Django app for IPO management
- `backend/ipo_portal/` - Django project settings and configuration
- `frontend/static/` - Static files (CSS, JS, images)

## Database
- **Engine:** PostgreSQL
- **Configuration:** See `backend/ipo_portal/settings.py` under `DATABASES`
- **Migration:** All data migrated from SQLite using Django's `dumpdata` and `loaddata` commands

## Key Features
- User authentication (login, registration)
- Admin dashboard for IPO management
- Public dashboard for viewing IPOs
- REST API endpoints for IPO data
- Image upload support for IPO logos
- Pagination and filtering for scalable data access

## Data Migration Steps
1. Export data from SQLite:
   ```bash
   python manage.py dumpdata --output all_sqlite_data.json
   ```
2. Switch to PostgreSQL in `settings.py`
3. Run migrations:
   ```bash
   python manage.py migrate
   ```
4. Import data:
   ```bash
   python manage.py loaddata all_sqlite_data.json
   ```

## Main Models
- `IPO`: Stores company IPO details, including logo (ImageField)
- `UserProfile`: Extends Django user model with roles

## API Endpoints
- `/api/ipo/` - List and create IPOs (admin only for create)
- `/api/ipo/<pk>/` - Retrieve, update, delete IPOs (admin only for update/delete)
- `/api/stats/` - IPO statistics

## Permissions
- Admin users can manage IPOs
- Authenticated users can view IPOs
- Custom permission classes for API endpoints

## Error Handling
- Robust error handling in views and APIs
- User-friendly messages for authentication and data errors

## Static Files
- All static files are stored in `frontend/static/`
- Django static files settings should point to this directory

## Requirements
- See `backend/requirements.txt` for all Python dependencies

## How to Run
1. Install dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```
2. Start PostgreSQL server
3. Run migrations:
   ```bash
   python backend/manage.py migrate
   ```
4. Start development server:
   ```bash
   python backend/manage.py runserver
   ```

## Troubleshooting
- Ensure all required Python packages are installed
- Verify PostgreSQL connection settings
- Install Pillow for image support
- Use Django admin to verify data

## Contact
For technical support, contact the project maintainer.
