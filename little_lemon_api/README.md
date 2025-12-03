# Little Lemon API (Django REST Framework)

This is a complete scaffold for the **Little Lemon** restaurant API which handles menu items and table bookings.

## Features
- Django + Django REST Framework
- MySQL-compatible configuration (sample)
- Menu and Booking APIs (CRUD)
- User registration + JWT authentication (SimpleJWT)
- Basic unit tests (models + API)
- Example Insomnia/HTTP requests in `docs/insomnia_requests.http`

## Quick start (development)
1. Create a virtualenv:
   ```bash
   python -m venv venv
   source venv/bin/activate    # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

2. Configure your database in `little_lemon_project/settings.py` (or use environment variables).
   Example MySQL settings are included (commented).

3. Apply migrations and create superuser:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. Run development server:
   ```bash
   python manage.py runserver
   ```

5. API endpoints:
   - `POST /api/auth/register/` — register user
   - `POST /api/auth/token/` — get JWT token (username/password)
   - `GET /api/menu/` — list menu items
   - `POST /api/bookings/` — create booking
   - etc.

## Testing with Insomnia
There is a simple HTTP file with sample requests at `docs/insomnia_requests.http`.

## Notes
- Replace SECRET_KEY and DEBUG settings when deploying.
- This is a scaffold — add production hardening, validations, rate-limiting and business rules as needed.
