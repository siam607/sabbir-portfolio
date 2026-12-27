# Md. Sabbir Ahmed Siam — Developer Portfolio

A responsive, Django-powered portfolio website for showcasing software development and AI/ML work. Portfolio content is managed through a custom Django admin panel, so key sections can be updated without editing templates.

## Features

- Responsive portfolio sections for the profile, skills, projects, services, experience, articles, and contact information.
- Django admin tools for managing portfolio content, visibility, and display order.
- Image uploads for portfolio media, including individual skill logos.
- Contact form with server-side validation, saved enquiries, and basic per-IP rate limiting.
- Editable site identity, SEO metadata, profile details, and social links.
- SQLite for local development; Bootstrap, Bootstrap Icons, and Google Fonts are loaded from CDNs.

## Technology

- Python 3.10+
- Django 5.2+
- SQLite
- Pillow
- HTML, CSS, and JavaScript

## Getting started

### Prerequisites

- Python 3.10 or newer
- pip
- An internet connection for the frontend libraries and fonts loaded from CDNs

### Windows PowerShell

From the repository root—the directory containing `manage.py`—run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) to view the site.

### macOS or Linux

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Admin panel

Create an administrator account, then start the development server:

```bash
python manage.py createsuperuser
python manage.py runserver
```

Sign in at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/). The dashboard provides tools for editing the site profile, skills, projects, services, experience, articles, gallery, payment options, and contact enquiries.

To add a skill logo, open **Skills**, create or edit a skill, and upload an image in the **Icon image** field. If no image is uploaded, the skill's existing text or built-in icon is shown.

## Contact form

The public form submits to `POST /contact/submit/`. Valid enquiries are stored in the database. Invalid submissions receive a validation response, and the endpoint applies a basic limit of five requests per IP address per minute.

## Run tests

```bash
python manage.py test main_app
```

## Project structure

```text
.
├── manage.py
├── requirements.txt
├── main_app/
│   ├── migrations/
│   ├── static/
│   │   ├── css/
│   │   ├── files/
│   │   ├── images/
│   │   └── js/
│   ├── templates/
│   │   └── admin/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── media/                 # Uploaded portfolio media
└── sabbir_portfolio/      # Django project settings and URL configuration
```

## Production deployment

The included settings are intended for local development. Before deploying, configure a secure secret key, disable debug mode, set allowed hosts, use a production-ready database and shared cache, and configure static and uploaded-media hosting. Do not commit credentials or production secrets.
