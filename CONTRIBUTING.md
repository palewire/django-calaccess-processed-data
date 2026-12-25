# Contributing

Clone the repository, move into the directory, and prepare the checkout.

```sh
make bootstrap
```

It works in the main checkout or a linked worktree, and installs the locked
dependencies with [uv](https://docs.astral.sh/uv/).

Install pre-commit to run quick automatic fixes against your work.

```sh
uv run pre-commit install
```

Run the fast, non-mutating checks (lint, format, types, dependencies, workflows).

```sh
make check
```

Run the full local suite before opening a pull request. It adds the tests and a
package build.

```sh
make verify
```

The tests need a PostgreSQL server (the models and the code that loads them use
PostgreSQL features) but no network access. `tests/settings.py` connects to
`localhost:5432` as user `test` with password `test` and database
`calaccess_processed`; set `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD` or
`PGDATABASE` to use another server. The CI workflow starts a PostgreSQL service
container with those same values. Nothing in the test suite calls the California
Secretary of State website or the Internet Archive (HTTP calls are mocked and
archive storage is switched off), so there are no `live` tests.

The package depends on released versions of `django-calaccess-raw-data` and
`django-calaccess-scraped-data`, which both require Django 4.0. That limits the
package to Django 4.0, which works on Python 3.8 to 3.12 (Django 4.0 imports the
`cgi` module that Python 3.13 removed). The development tools need Python 3.12;
run the tests on an older Python with `make install-test UV_PYTHON=3.8` and
`make test UV_PYTHON=3.8`.

## The example project

`example/` is a small Django project for trying the app in a browser. Run it
with `make runserver` or `make shell`. It expects a local PostgreSQL database
(see `example/project/settings_local.py.template`) and installs
`psycopg2-binary` from the `example` dependency group.

## Releasing

The version comes from git tags. A maintainer pushes a tag, and the
"Testing and distribution" workflow builds the package and publishes it to PyPI
with the `PYPI_API_TOKEN` secret. `make ship` still uploads a build by hand.
Agents must not create tags, releases or package publications without explicit
human approval.
