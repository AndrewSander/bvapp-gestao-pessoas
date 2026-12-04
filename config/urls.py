"""Rotas da aplicação acadêmica."""

from django.urls import include, path

from . import views


urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("perfil/", views.selecionar_perfil, name="selecionar-perfil"),
    path("cooperados/", include("cooperados.urls")),
]
urlpatterns.append(path("cargos/", include("cargos_corporativos.urls")))
urlpatterns.append(path("atribuicoes/", include("cooperados.atribuicoes_urls")))
urlpatterns.append(path("usinas/", include("usinas.urls")))
