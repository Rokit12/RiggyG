# Riggy G 2027: supporters' site (Django)

This is an unofficial supporters' website for Rigathi Gachagua's 2027 presidential bid, built with Django. The pledges, milestones and "road to August" steps are stored in the database and can be edited in Django admin.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate           # creates the database and loads the starting content
python manage.py createsuperuser   # for /admin
python manage.py runserver
```

Then open http://127.0.0.1:8000/ for the site and http://127.0.0.1:8000/admin/ to edit content.

## Project layout

```
config/                     settings, URLs
campaign/
  models.py                 Pledge, Milestone, RoadStep
  admin.py                  admin screens (edit order, publish or hide)
  views.py                  home page and countdown
  migrations/0002_seed_content.py   starting content
  templatetags/campaign_icons.py    pledge icons
  templates/campaign/home.html
  static/campaign/          css/site.css, js/countdown.js, img/gachagua.jpg
```

## Settings (environment variables)

| Variable | Default | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | dev key | **Set this in production** |
| `DJANGO_DEBUG` | `1` | Set to `0` in production |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma-separated hostnames |
| `ELECTION_DATE` | `2027-08-10` | Polling day used by the countdown |

## Host on GitHub Pages (free)

GitHub Pages only serves static files, so the project includes a command that renders the Django site to plain HTML:

```bash
python manage.py build_site        # writes docs/index.html + docs/static/
```

The built site uses relative links, so it works at `https://<username>.github.io/<repo-name>/`. There are two ways to publish it:

**Option A: automatic (recommended)**
1. Create a GitHub repository and push this project to the `main` branch.
2. In the repository, go to **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**.
3. Every push to `main` then runs `.github/workflows/pages.yml`, which runs the tests, builds the site and publishes it. The address appears under **Actions** and **Settings → Pages**.

**Option B: from the `docs/` folder**
1. Run `python manage.py build_site` and commit the `docs/` folder.
2. Under **Settings → Pages**, choose **Deploy from a branch** with branch `main` and folder `/docs`.
3. Run the build again and commit after each content change.

To push the project for the first time:

```bash
git init
git add .
git commit -m "Riggy G 2027 supporters site"
git branch -M main
git remote add origin https://github.com/<username>/<repo-name>.git
git push -u origin main
```

On GitHub Pages, edit the content in Django admin locally, run `build_site`, then commit and push. Django admin itself does not run on Pages.

## Deploy as a full Django app

For production: set `DJANGO_DEBUG=0`, a strong `DJANGO_SECRET_KEY` and your domain in `DJANGO_ALLOWED_HOSTS`, then run `python manage.py collectstatic`. Serve the app with gunicorn (or similar), and serve `staticfiles/` with WhiteNoise or your web server.

## Tests

```bash
python manage.py test
```

## Note

This page is not run or endorsed by Rigathi Gachagua, the DCP or the United Opposition. Keep that notice in place, and only use photos you have permission to publish.
