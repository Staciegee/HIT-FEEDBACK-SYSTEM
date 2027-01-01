from django.contrib import admin
from django.urls import include, path
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def health(request):
    return Response({
        "status": "ok",
        "message": "Django backend is connected",
    })


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/health/", health),
    path("api/v1/", include("accounts.urls")),
    path("api/v1/", include("departments.urls")),
    path("api/v1/feedback/", include("feedback.urls")),
    path("api/v1/reports/", include("reports.urls")),
]