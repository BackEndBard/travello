# Travello

Travello is a travel website built with **Django**. It lists popular Indian destinations, gives each city its own page, lets users register and log in, and collects messages through a contact form. A **REST API** (Django REST Framework) exposes destinations, bookings, enquiries and authentication.

## Features

- Home page with destination cards (photo, name, tagline, price and special-offer badge) loaded from the database
- Dedicated pages for Pune, Hyderabad, Bengaluru, Jodhpur, Jaipur, Mumbai and Surat
- User registration, login and logout
- Contact form that saves messages to the database
- Trip estimate calculator at `/calc/`
- Django admin panel to manage destinations, bookings and enquiries
- REST API with token authentication

## Tech Stack

- Python 3.13, Django
- Django REST Framework, django-cors-headers
- PostgreSQL (SQLite also works for local testing)
- HTML, CSS, JavaScript (Bootstrap-based template)

## Project Structure

```
coder/
├── coder/        # project settings and main URL configuration
├── travello/     # destinations, city pages, contact form, REST API
├── accounts/     # registration, login, logout
├── calc/         # trip estimate calculator
├── templates/    # HTML templates
├── static/       # CSS, JavaScript, images
├── media/        # uploaded destination photos (not tracked by Git)
├── manage.py
└── requirements.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/BackEndBard/travello.git
cd travello
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

Open `coder/settings.py` and set your database details under `DATABASES`.

**PostgreSQL**

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'coder',
        'USER': 'postgres',
        'PASSWORD': 'your-password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

Create the database first (for example in pgAdmin): `CREATE DATABASE coder;`

**SQLite (quick start, no setup needed)**

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

### 5. Run migrations and create an admin user

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6. Start the server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

### 7. Add destinations

Go to http://127.0.0.1:8000/admin/, log in, and add destinations with a name, image, description (tagline), price and offer flag. They will appear on the home page.

## Main Pages

| URL | Description |
|---|---|
| `/` | Home page with all destinations |
| `/contact/` | Contact form |
| `/city/<name>/` | City page (login required), e.g. `/city/surat/` |
| `/calc/` | Trip estimate calculator |
| `/accounts/register/` | Create an account |
| `/accounts/login/` | Log in |
| `/admin/` | Admin panel |

## REST API

Base URL: `/api/`

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| GET | `/api/destinations/` | List destinations (`?search=`, `?offer=true`, `?max_price=`) | Public |
| GET | `/api/destinations/<id>/` | Destination details | Public |
| POST | `/api/destinations/` | Create a destination | Admin |
| POST | `/api/auth/register/` | Register and get a token | Public |
| POST | `/api/auth/login/` | Log in and get a token | Public |
| POST | `/api/auth/logout/` | Delete the token | Token |
| GET / POST | `/api/bookings/` | List or create your bookings | Token |
| DELETE | `/api/bookings/<id>/` | Cancel a booking | Token |
| POST | `/api/enquiry/` | Send a contact enquiry | Public |

Send the token in the request header:

```
Authorization: Token <your-token>
```

**Example: register a user**

```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username": "test1", "email": "test1@example.com", "password": "secret123"}'
```

## Screenshots

Add screenshots of the home page and a city page here.

## Future Improvements

- Online payment for bookings
- Reviews and ratings for destinations
- Wishlist and trip planner
- Deployment on a cloud platform

## Author

**Devang**
GitHub: [@BackEndBard](https://github.com/BackEndBard)

## Acknowledgements

The front-end template is by [Colorlib](https://colorlib.com) and is licensed under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
