#!/usr/bin/env bash
# Local and Codespaces testing only.
set -e
export DJANGO_DEBUG=1
export DJANGO_SECRET_KEY="${DJANGO_SECRET_KEY:-$(python -c 'import secrets; print(secrets.token_urlsafe(50))')}"
pip install -q -r requirements.txt
python manage.py migrate -v0
python manage.py shell -c 'from accounts.models import University; University.objects.get_or_create(name="Federal University Birnin Kebbi")'
python manage.py runserver
