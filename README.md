# Records Project (Django)

A minimal Django app to add records to the database and display them on the homepage.

## Setup

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Admin (optional)
```bash
python manage.py createsuperuser
```
