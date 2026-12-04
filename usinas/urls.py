from django.urls import path

from . import views

urlpatterns = [
    path("", views.lista, name="usinas-lista"),
    path("nova/", views.novo, name="usinas-nova"),
    path("<int:usina_id>/", views.detalhes, name="usinas-detalhes"),
    path("<int:usina_id>/editar/", views.editar, name="usinas-editar"),
    path("<int:usina_id>/status/", views.status, name="usinas-status"),
    path("<int:usina_id>/rateios/", views.rateios, name="usinas-rateios"),
    path("<int:usina_id>/associacoes/", views.associacoes, name="usinas-associacoes"),
]
