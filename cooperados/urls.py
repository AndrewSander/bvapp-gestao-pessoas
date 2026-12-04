from django.urls import path

from . import views


urlpatterns = [
    path("", views.lista, name="cooperados-lista"),
    path("novo/", views.novo, name="cooperados-novo"),
    path("<int:cooperado_id>/", views.detalhes, name="cooperados-detalhes"),
    path("<int:cooperado_id>/editar/", views.editar, name="cooperados-editar"),
    path("<int:cooperado_id>/excluir/", views.excluir, name="cooperados-excluir"),
    path("<int:cooperado_id>/status/", views.status, name="cooperados-status"),
]
