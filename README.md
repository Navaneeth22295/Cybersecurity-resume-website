# Navaneeth Sivaprasad — Resume Website (Flask)

A dark & sleek resume website built with Python (Flask) + Jinja2 templating.

## Project Structure

```
navaneeth-cyber-site/
├── app.py                  ← Flask app + all resume data
├── requirements.txt
├── templates/
│   └── index.html          ← Jinja2 HTML template
└── static/
    ├── css/style.css       ← All styles
    └── js/script.js        ← Cursor & scroll animations
```

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the development server
python app.py

# 3. Open in browser
http://localhost:5000
```

## How to Customize

All resume content lives in **`app.py`** — no need to touch the HTML template.
Just edit the Python dictionaries and lists:

- `profile` — name, title, summary, stats, location, contact
- `experience` — jobs with bullets and tags
- `projects` — project cards
- `skills` — skill groups
- `education` — degrees
- `certifications` — certs

## Adding a Profile Photo

In `templates/index.html`, replace:
```html
<div class="profile-initials">NS</div>
```
With:
```html
<img src="{{ url_for('static', filename='img/photo.jpg') }}" 
     alt="Navaneeth Sivaprasad" 
     style="width:100%;height:100%;object-fit:cover;" />
```
Then add your photo to `static/img/photo.jpg`.

## Deploying

Works with any Python host:
- **Render** — connect GitHub repo, set start command to `python app.py`
- **Railway** — auto-detects Flask
- **Heroku** — add a `Procfile`: `web: python app.py`
- **PythonAnywhere** — free tier available

For production, set `debug=False` in `app.py` and use gunicorn:
```bash
pip install gunicorn
gunicorn app:app
```
