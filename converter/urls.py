from django.urls import path
from . import views

urlpatterns = [
    path("", views.convert_temperature, name="convert_temperature"),
]
