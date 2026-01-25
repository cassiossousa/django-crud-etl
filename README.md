# django-crud-etl

![Coverage](coverage.svg)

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

To format the files automatically, use:

```bash
bash scripts/format.sh
```

To only validate if the code is adequate for the formatters (the case for CI/CD pipelines), use:

```bash
bash scripts/check.sh
```

For docstrings, it uses `pydocstyle` to check their presence on functions and classes, based on [`PEP257`](https://peps.python.org/pep-0257/). To check the code for missing docstrings, use:

```bash
bash scripts/check-docs.sh
```

Following `PEP224` was an idea for this project, but [this PEP was rejected by the Python community](https://peps.python.org/pep-0224/).

## Testing

This code uses the Django testing toolbox for its tests. In order to run them, use:

```bash
python manage.py test
```

## ETL Setup

This project also has a simple implementation of an `etl` module that interacts with the `Product` model setup in the `api` module.

To run it:

```bash
python manage.py import_products
```
