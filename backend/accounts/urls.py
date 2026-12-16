from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import AuditedLoginView, me

urlpatterns = [
    path('auth/login/', AuditedLoginView.as_view(), name='login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('auth/me/', me, name='me'),
]