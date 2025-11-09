from django.urls import path
from . import views
urlpatterns = [
    path("mapa/", views.mapa_inscritos, name="mapa_inscritos"),
    path("api/inscritos/", views.api_inscritos, name="api_inscritos"),
]
