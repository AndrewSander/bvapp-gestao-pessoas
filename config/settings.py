"""Configurações do ambiente acadêmico do BVapp — Gestão de Pessoas."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = "uso-academico-exclusivamente-local-nao-publicar-em-producao"
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]

INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "cooperados.apps.CooperadosConfig",
    "usinas.apps.UsinasConfig",
    "cargos_corporativos.apps.CargosCorporativosConfig",
]

MIDDLEWARE = [
    "django.middleware.csrf.CsrfViewMiddleware",
]
ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": ["config.context_processors.painel"],
        },
    }
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }
}

LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Fortaleza"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]

JSON_DATA_DIR = Path(
    os.environ.get("BVAPP_JSON_DATA_DIR", BASE_DIR / "data")
).resolve()

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
