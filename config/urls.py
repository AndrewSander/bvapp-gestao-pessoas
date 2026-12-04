"""Rotas da aplicação acadêmica."""

from django.urls import include, path


urlpatterns = [path("cooperados/", include("cooperados.urls"))]
