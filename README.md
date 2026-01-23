# django-crud-etl

Small proof-of-concept for a CRUD+ETL system using Django, using `venv` to instantiate a virtual environment, and dependencies pinned in `requirements.txt`.

## Python & pip versions used

* `Python`: 3.14.2
* `pip`: 25.3

## Running locally

After cloning this repository, go to its root:

```bash
cd django-crud-etl
```

It is strongly recommended to always run it from a virtual environment, in order to isolate this project's requirements from other Python projects:

```bash
python -m venv venv
source venv/Scripts/activate
```

Install its requirements:

```bash
pip install -r requirements.txt
```

Migrate and run the Django server:

```bash
python manage.py migrate
python manage.py runserver
```
