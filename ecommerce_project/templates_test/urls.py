from django.urls import path
from .views import test_view, resumen_view

app_name = "templates_test"

urlpatterns = [
    path("", test_view, name="test_view"),
    path("resumen/", resumen_view, name="resumen"),
]
