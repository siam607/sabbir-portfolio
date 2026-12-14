# Siam Portfolio Frontend

A responsive dark-themed portfolio frontend based on the approved visual mockup.

## Run locally
1. Install dependencies: `python -m pip install -r requirements.txt`.
2. From the `sabbir_portfolio` directory, run `python manage.py migrate`.
3. Set `GEMINI_API_KEY` in the environment to enable the chat. Never put the key in HTML/JavaScript or commit it.
4. Run `python manage.py runserver` and visit `http://127.0.0.1:8000`.

The contact form saves messages to the Django database. The chat uses Django's `/api/chat/` endpoint to call Gemini; the API key remains server-side. Chat requests are limited to 500 characters and have a basic per-IP rate limit. The default local-memory cache is not shared across multiple production workers; configure a shared cache and secret environment variables for production.

On Windows PowerShell, set the key for the current terminal session with `$env:GEMINI_API_KEY = "your-key"` before starting Django. Do not save an actual key in the project.

## Replace these placeholders
- `sabbir_portfolio/main_app/static/images/profile-placeholder.svg`: replace with your professional portrait and update its path in the template.
- `sabbir_portfolio/main_app/static/files/Md. Sabbir Ahmed Siam_CV.pdf`: the CV PDF is included and linked from the Download CV buttons.
- Project card links `href="#"`: add verified GitHub repository and live demo URLs.
- Project descriptions and technology tags: verify and edit to match the actual projects.

## Django integration notes
The frontend assets are stored in `sabbir_portfolio/main_app/static/`. The templates use a shared `base.html` and keep each section file directly inside `main_app/templates/`. Contact messages are stored in SQLite; no custom admin panel is included.
- The contribution grid is decorative, not live GitHub contribution data.

Bootstrap, Bootstrap Icons, and Google Fonts are loaded from CDNs and need an internet connection.

## Project structure
```text
sabbir_portfolio/
├── manage.py
└── main_app/
    ├── templates/
    │   ├── base.html
    │   ├── index.html
    │   ├── home.html
    │   ├── about.html
    │   ├── contact.html
    │   ├── projects.html
    │   ├── services.html
    │   ├── experience.html
    │   └── ...
    └── static/
        ├── css/
        │   └── style.css
        ├── files/
        │   └── Md. Sabbir Ahmed Siam_CV.pdf
        ├── images/
        │   ├── payments/
        │   └── ...
        └── js/
            └── main.js
```
