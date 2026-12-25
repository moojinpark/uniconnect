# UniConnect
Django foundation: sign-up, login, universities and student verification. SQLite locally, PostgreSQL through DATABASE_URL.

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

## Try it in a Codespace
    bash dev.sh
Open forwarded port 8000. For an admin account, in a second terminal:
    DJANGO_SECRET_KEY=setup python manage.py createsuperuser

Set DATABASE_URL to use PostgreSQL.
