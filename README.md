# Django Voting App

A local movie and TV series voting app built with Django and SQLite. Browse the two catalogs, vote for a title, and see the results ranked by vote count. Django Admin lets you add titles and upload optional covers.

## Run locally

Requires Python 3.11 or later. Run these commands in PowerShell from the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe voting_project/manage.py migrate
.\.venv\Scripts\python.exe voting_project/manage.py seed_demo
$env:DJANGO_DEBUG = "1"
.\.venv\Scripts\python.exe voting_project/manage.py runserver
```

Open [the voting app](http://127.0.0.1:8000/). Choose **Movies** or **Series**, vote for a demo title, and check **Results**. Running `seed_demo` again leaves existing titles and vote totals in place.

To manage the catalog, create your own local admin user with `.\.venv\Scripts\python.exe voting_project/manage.py createsuperuser` and open [Django Admin](http://127.0.0.1:8000/admin/). The local server serves uploaded covers from `voting_project/media/`. The pages use Bootstrap CSS from a CDN.

## Voting behavior

The app records votes through POST forms and redirects to the results page, so refreshing results leaves vote totals unchanged. Django updates each count in the database and breaks ranking ties by title name. This is a local coursework demo with anonymous voting, so a person can vote more than once.

## Tests

```powershell
.\.venv\Scripts\python.exe voting_project/manage.py test voting_app
```

The tests exercise movie and series voting, ranking order, catalog entries with and without covers, and the demo catalog command.
