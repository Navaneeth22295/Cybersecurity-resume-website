# Navaneeth Sivaprasad — Cybersecurity Resume Website

> A dark & sleek personal resume website built with **Python (Flask)** + **Jinja2** templating, deployed live on Render.

🌐 **Live Site:** [cybersecurity-resume-website.onrender.com](https://cybersecurity-resume-website.onrender.com)

---

## About

This is a fully responsive, single-page resume website for **Navaneeth Andezhath Sivaprasad** — Cybersecurity Operations Analyst (Endpoint Security & Application Security) based in Toronto, ON, Canada.

The site features a dark aesthetic with cyan accents, custom cursor, scroll-reveal animations, and sections for experience, projects, skills, education, certifications, and contact.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask |
| Templating | Jinja2 |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Fonts | Google Fonts (Cormorant Garamond, DM Mono) |
| Deployment | Render (free tier) |
| Version Control | Git + GitHub |

---

## Project Structure
```
navaneeth-cyber-site/
├── app.py                  ← Flask app + all resume data
├── requirements.txt        ← Python dependencies
├── templates/
│   └── index.html          ← Jinja2 HTML template
└── static/
    ├── css/
    │   └── style.css       ← All styles & animations
    ├── js/
    │   └── script.js       ← Cursor & scroll-reveal effects
    └── img/
        └── photo.jpg       ← Profile photo (add your own)
```

---

## Run Locally

**Requirements:** Python 3.8+
```bash
# 1. Clone the repo
git clone https://github.com/Navaneeth22295/Cybersecurity-resume-website.git
cd Cybersecurity-resume-website

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the development server
python app.py

# 4. Open in browser
http://127.0.0.1:5000
```

---

## Deployment (Render)

This site is deployed on [Render](https://render.com) using **Gunicorn** as the production WSGI server.

| Setting | Value |
|---|---|
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |
| Environment | Python 3 |
| Plan | Free |

> **Note:** The free Render tier spins down after inactivity. The first visit may take 30–60 seconds to wake up. Use [UptimeRobot](https://uptimerobot.com) (free) to ping the site every 5 minutes and keep it awake.

---

## Customization

All resume content lives in **`app.py`** as Python variables — no HTML editing needed.

| Variable | What to edit |
|---|---|
| `name`, `title`, `summary` | Hero section text |
| `stats` | Key numbers (years exp, metrics) |
| `experience` | Job history, bullets, tech tags |
| `projects` | Project cards |
| `skills` | Skill category lists |
| `education` | Degrees and dates |
| `certifications` | Cert names and notes |
| `email`, `phone`, `linkedin` | Contact details |

---

## Adding a Profile Photo

1. Create the folder `static/img/`
2. Add your photo as `static/img/photo.jpg`
3. In `templates/index.html`, replace:
```html
<div class="profile-initials">NS</div>
```

With:
```html
<img src="{{ url_for('static', filename='img/photo.jpg') }}"
     alt="Navaneeth Sivaprasad"
     style="width:100%;height:100%;object-fit:cover;" />
```

---

## Features

- Dark & sleek design with cyan accent palette
- Custom animated cursor with trail effect
- Scroll-reveal animations on all sections
- Fully responsive — mobile & desktop
- Active nav link highlighting on scroll
- All content driven from Python — no hardcoded HTML
- Sections: Hero · Experience · Projects & Labs · Skills · Education · Certifications · Contact

---

## Author

**Navaneeth Andezhath Sivaprasad**  
Cybersecurity Operations Analyst · .NET Developer · Toronto, ON

- 📧 navaneeth.as22295@gmail.com
- 📞 +1 437-808-2639
- 🔗 [LinkedIn](https://linkedin.com/in/navaneeth-andezhath-sivaprasad)
- 🌐 [Live Site](https://cybersecurity-resume-website.onrender.com)

---

## License

This project is open source and available for personal use and adaptation.


