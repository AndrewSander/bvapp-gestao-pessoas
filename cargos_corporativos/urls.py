from django.urls import path

from . import views


urlpatterns = [
    path("", views.lista, name="cargos-lista"),
    path("novo/", views.novo, name="cargos-novo"),
    path("<int:cargo_id>/", views.detalhes, name="cargos-detalhes"),
    path("<int:cargo_id>/editar/", views.editar, name="cargos-editar"),
    path("<int:cargo_id>/status/", views.status, name="cargos-status"),
    path("<int:cargo_id>/historico/", views.historico, name="cargos-historico"),
]
