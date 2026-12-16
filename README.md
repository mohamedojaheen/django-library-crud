# Django Library

**A library catalogue with validated forms, an admin panel and a re-authentication step for sensitive actions, covered by tests.**

[![Tests](https://github.com/mohamedojaheen/django-library-crud/actions/workflows/ci.yml/badge.svg)](https://github.com/mohamedojaheen/django-library-crud/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white) ![Bootstrap](https://img.shields.io/badge/Bootstrap-7952B3?logo=bootstrap&logoColor=white)

![Home page listing sample books](docs/home.png)

## Features

- Browse all books and open a detail page
- Add books through a validated model form
- Add authors only after **signing in again** as staff, once per submission
- Manage everything in the Django admin
- CSRF protection, and redirects limited to this site

## Pages

| URL | Purpose | Access |
|---|---|---|
| `/` | All books | Public |
| `/book/<id>/` | Book details | Public |
| `/add_book/` | New book | Public |
| `/add_author/` | New author | Staff re-authentication |
| `/reauthenticate/` | Confirm staff credentials | Public |
| `/admin/` | Django admin | Admin login |

## Data model

```mermaid
erDiagram
    AUTHOR ||--o{ BOOK : writes
    AUTHOR { string name
             int birth_year }
    BOOK { string title
           decimal price
           date publication_date }
```

## Re-authentication flow

```mermaid
sequenceDiagram
    participant U as User
    participant A as add_author
    participant R as reauthenticate
    U->>A: open form
    A->>R: redirect, not verified
    U->>R: staff username and password
    R->>A: verified, redirect back
    U->>A: submit author
    A->>A: save, clear the verification
```

## Run it

```bash
git clone https://github.com/mohamedojaheen/django-library-crud.git
cd django-library-crud
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Tests

```bash
python manage.py test
```

Seven tests cover listing, details, adding a book, the re-authentication gate, its single use, the sign-in page and refusal of external redirects. GitHub Actions runs them on every push.

## Project structure

```
final_project/     Settings and URL routes
library/           Models, forms, views, templates, tests
manage.py
```

## Deploying

Set `DJANGO_SECRET_KEY`, turn `DEBUG` off and set `ALLOWED_HOSTS`. Consider requiring login to add books, and rate-limiting the re-authentication form.
