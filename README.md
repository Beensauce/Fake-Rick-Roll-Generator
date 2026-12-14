# Fake Rick Roll Generator — Django

[![YouTube Channel](https://img.shields.io/badge/YouTube-@Beensauce-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@Beensauce)
[![Live Demo](https://img.shields.io/badge/Live_Demo-beensauce.pythonanywhere.com-4CAF50?style=for-the-badge&logo=python&logoColor=white)](https://beensauce.pythonanywhere.com/)
[![Django](https://img.shields.io/badge/Django-5.x-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

> **Watch the full tutorial series on YouTube:** [@Beensauce playlist](https://www.youtube.com/playlist?list=PLS5zQB3vS-KU)

## 🎬 About This Project

A full-stack Django web app that lets users generate custom "Rick Roll" prank links with realistic social media previews. Users fill out a form with a custom title, description, thumbnail, and message, Django saves it to the database, generates a unique shareable URL, and serves Open Graph meta tags so the link looks legit when shared.

**This is a free, step-by-step YouTube tutorial series** where we build the project from scratch, episode by episode.

---
## Tutorial Series

| Episode | Topic | Branch |
|---------|-------|--------|
| Ep 1 | Project Setup & VM | `episodes/01-project-setup-and-understanding` |
| Ep 2 | Models & Admin | `episodes/02-intro-to-models-and-views` |
| Ep 3 | Forms & First Rick Roll | `episodes/03-first-form-and-rick-roll-page` |
| Ep 4 | Custom Save & Image Optimization | `episodes/04-custom-code-and-transforming-image` |

Each episode has its own branch so you can follow along or skip ahead. The `main` branch always has the latest finished code.

## Getting Started

### Prerequisites
- Python 3.10+
- Django 4.x / 5.x
- Pillow
- GeoIP
And others, can be found in requirements.txt

### Installation

```bash
# 1. Clone the repo
git clone https://github.com/Beensauce/Fake-Rick-Roll-Generator.git
cd Fake-Rick-Roll-Generator

# 2. Create and activate a virtual environment
python -m venv venv (Could be python3)
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Create a superuser (optional, for admin panel)
python manage.py createsuperuser

# 6. Start the dev server
python manage.py runserver
```

### Images and IP location credits
Bean sauce: https://bit.ly/4kLAOes
Harry Maguire: https://bit.ly/3MGRpUb
Juicy Burger: https://bit.ly/3MGLeQa
Geolocation by DB-IP: https://db-ip.comI
