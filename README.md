# Django Library

**A small library catalogue with books, authors and a protected author form.**

[![Tests](https://github.com/mohamedojaheen/django-library-crud/actions/workflows/ci.yml/badge.svg)](https://github.com/mohamedojaheen/django-library-crud/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)

![Home page listing sample books](docs/home.png)

## Features

- Browse books and view their details
- Add books through a validated form
- Adding an author requires staff re-authentication, once per submission
- Full management through the Django admin

## Model

```mermaid
erDiagram
    AUTHOR ||--o{ BOOK : writes
    AUTHOR { string name
             int birth_year }
    BOOK { string title
           decimal price
           date publication_date }
```

## Run it

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

This is configured for local development. Set `DJANGO_SECRET_KEY`, turn off `DEBUG` and set `ALLOWED_HOSTS` before deploying.
