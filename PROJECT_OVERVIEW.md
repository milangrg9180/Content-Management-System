# Project Overview

This project is a Django-based content management website with both frontend management pages and REST APIs.

## Tech Stack

- Python 3.12
- Django 6.0.2
- Django REST Framework 3.17.1
- SQLite (default Django database)
- Pillow 12.1.0 (image handling for `ImageField`)
- Bootstrap 5.3.2 (via CDN)
- Custom CSS in `static/css/style.css`

## Django Apps

- `homepage`
- `services`
- `blog`
- `contact`

## Main Routes

- `/` - homepage
- `/services/`
- `/blog/`
- `/contact/`
- `/signup/`
- `/admin/`
- `/api/` - API root (DRF router)

## API Endpoints (CRUD)

- `/api/blogs/`
- `/api/services/`
- `/api/contacts/`
- `/api/homepage-sections/`

Each endpoint supports standard CRUD operations:
- `GET` list/detail
- `POST` create
- `PUT/PATCH` update
- `DELETE` remove

## Frontend CRUD Pages

- Blog:
  - `/blog/create/`
  - `/blog/<id>/edit/`
  - `/blog/<id>/delete/`
- Services:
  - `/services/create/`
  - `/services/<id>/edit/`
  - `/services/<id>/delete/`

## UI and Branding Updates

- Homepage, blog, and service sections were redesigned with cleaner card-based UI.
- Site branding was updated to **CMS**.
- Weather widget integration was removed from homepage.

## Notes

- Static and media settings are configured in `cms/cms/settings.py`.
- No dependency manifest (`requirements.txt` or `pyproject.toml`) is currently present in the repo root.
