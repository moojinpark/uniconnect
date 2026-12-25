# UniConnect
Django foundation: sign-up, login, universities and student verification. SQLite for now.

## Run
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    export DJANGO_SECRET_KEY=<long random value> DJANGO_DEBUG=1
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Admin: http://localhost:8000/admin/ (superusers only). Create a University first.
`.env.example` lists the variables; the app does not load `.env` files itself.

## Test
    python manage.py test

Not deployable yet: no production server, database or static file setup.
