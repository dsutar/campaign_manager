# Campaign Manager (Django + DRF)

A minimal **Campaign Manager** API for advertisers, campaigns, ad slots, bookings, and metrics.

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py seed
python manage.py runserver
```
Open: http://127.0.0.1:8000/api/

## Endpoints (router-based)
- `/api/advertisers/`
- `/api/campaigns/`
- `/api/ads/`
- `/api/adslots/`
- `/api/bookings/`
- `/api/metrics/`
- `/api/metrics/aggregate/?campaign_id=1&start=2025-09-15T00:00:00&end=2025-09-17T00:00:00`
