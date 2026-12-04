from django.urls import path

from . import atribuicoes_views as views


urlpatterns = [
    path("", views.lista, name="atribuicoes-lista"),
    path("<int:cooperado_id>/", views.detalhes, name="atribuicoes-detalhes"),
    path("<int:cooperado_id>/novo/", views.novo, name="atribuicoes-novo"),
    path("<int:cooperado_id>/substituir/", views.substituir, name="atribuicoes-substituir"),
    path("<int:cooperado_id>/historico/", views.historico, name="atribuicoes-historico"),
]
