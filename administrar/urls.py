# actividades/urls.py
from django.urls import path
from .views import ActividadListCreateView

urlpatterns = [
    path('actividades/', ActividadListCreateView.as_view(), name='actividades-list-create'),
]