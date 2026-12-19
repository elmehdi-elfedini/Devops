from django.contrib import admin
from django.conf import settings
from django.http import JsonResponse
from django.urls import path


def home(request):
    return JsonResponse({
        "message": "Django is running",
        "environment": "development" if settings.DEBUG else "production",
    })


def health(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("", home, name="home"),
    path("health/", health, name="health"),
    path("admin/", admin.site.urls),
]
