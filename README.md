# Car Sales (Django)

A simple Django web application to list cars with specs and images.

## Setup

1. Create a virtual environment and activate it:
   - Windows (PowerShell): `python -m venv venv; .\venv\Scripts\Activate.ps1`
   - Windows (cmd): `python -m venv venv && venv\Scripts\activate.bat`

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run initial migrations and create superuser:

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. Make migrations, migrate, then run the dev server:

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

5. Add sample data (option 1 — use script):

   ```bash
   python manage.py shell < scripts/create_sample_data.py
   ```

7. Upload car images under `media/cars/` or add via admin interface (http://127.0.0.1:8000/admin/).

 - A placeholder image is available at `static/images/placeholder.svg` for cars without images.

Note: In development (DEBUG=True) media files are served automatically by Django when using `runserver`. For production, configure a proper media and static files host and run `python manage.py collectstatic` to collect static files.

## Running tests

Run the test suite with:

```bash
python manage.py test
```

## Features

- List cars with pagination
- Car detail pages with image gallery and specs
- Search by make, model or year
- Filter cars by brand
- Admin interface for adding cars, brands and images


## Features

- Car list and detail pages
- Images gallery per car
- Admin interface for managing cars and images

