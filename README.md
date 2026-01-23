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

## Linting and PEP

This project uses `black` and `isort` as autoformatters for the code, in order to respect `PEP8` rules.

For docstrings, it uses `pydocstyle` to check their presence on functions and classes, based on [`PEP257`](https://peps.python.org/pep-0257/).

Following `PEP224` was an idea for this project, but [this PEP was rejected by the Python community](https://peps.python.org/pep-0224/).