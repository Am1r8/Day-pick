# Day pick

A small Django site that shows NASA's Astronomy Picture of the Day with its title and explanation. Built in April 2022.

## Run it

You need Python 3.10 or newer.

```
git clone https://github.com/Am1r8/Day-pick
cd Day-pick
pip install -r requirements.txt
python manage.py runserver
```

Open http://127.0.0.1:8000. You don't need a key to try it, because it uses NASA's public `DEMO_KEY`. That one allows only a small number of requests.

## Settings

All of them are environment variables, and all are optional.

| Name | What it does |
|---|---|
| `NASA_API_KEY` | Your own free key from [api.nasa.gov](https://api.nasa.gov/) |
| `DJANGO_SECRET_KEY` | Set this if you put the site online |
| `DJANGO_ALLOWED_HOSTS` | Your domain names, separated by commas |
| `DJANGO_DEBUG` | `1` shows error details while you work on it |

On days when NASA posts a video, the page has no background picture. When NASA's service is down, the page shows a server error.

Updated in December 2026 to Django 5.2 and tested with a sample answer. NASA's service was down that day, so the live picture wasn't checked.

Amir Soleimanian
