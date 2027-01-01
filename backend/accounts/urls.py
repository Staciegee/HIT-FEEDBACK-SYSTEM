
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from .views import AuditedLoginView, StaffUserViewSet, me

router = DefaultRouter()
router.register('staff', StaffUserViewSet, basename='staff')

urlpatterns = [
    path('auth/login/', AuditedLoginView.as_view(), name='login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('auth/me/', me, name='me'),
    path('', include(router.urls)),
]
