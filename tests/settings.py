"""Django settings for the test suite. The tests need a PostgreSQL server.

The defaults match the service container in the CI workflow. To use another
server, set PGHOST, PGPORT, PGUSER, PGPASSWORD or PGDATABASE.
"""

import os
from pathlib import Path

# The example project holds the test data (see example/test-data).
BASE_DIR = str(Path(__file__).resolve().parent.parent / "example")
SECRET_KEY = "calaccess-processed-tests"
DEBUG = False
USE_TZ = True
TIME_ZONE = "UTC"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
ROOT_URLCONF = "project.urls"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("PGDATABASE", "calaccess_processed"),
        "USER": os.environ.get("PGUSER", "test"),
        "PASSWORD": os.environ.get("PGPASSWORD", "test"),
        "HOST": os.environ.get("PGHOST", "localhost"),
        "PORT": os.environ.get("PGPORT", "5432"),
    }
}

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.humanize",
    "calaccess_raw",
    "calaccess_scraped",
    "calaccess_processed",
    "calaccess_processed_elections",
    "calaccess_processed_filings",
    "calaccess_processed_flatfiles",
    "opencivicdata.core.apps.BaseConfig",
    "opencivicdata.elections.apps.BaseConfig",
]

MIDDLEWARE = [
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# Never write to the Internet Archive from the tests.
CALACCESS_STORE_ARCHIVE = False
IA_STORAGE_COLLECTION = "test_collection"
IA_STORAGE_CONTRIBUTOR = "palewire"
IA_STORAGE_CREATOR = "palewire"
IA_STORAGE_PUBLISHER = "california-civic-data-coalition/django-calaccess-processed-data"
IA_STORAGE_MEDIATYPE = "data"
IA_STORAGE_SUBJECT = ["test"]
