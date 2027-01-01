
from rest_framework import viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from audit.utils import LOGIN, MANAGE_ACCOUNT, record
from .models import StaffUser
from .permissions import IsAdmin
from .serializers import StaffUserSerializer


class AuditedLoginView(TokenObtainPairView):
    """JWT login that records successful logins."""

    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)

        if response.status_code == 200:
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid()
            record(serializer.user, LOGIN, serializer.user.username)

        return response


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me(request):
    """Return information about the authenticated staff member."""

    user = request.user

    return Response({
        'username': user.username,
        'email': user.email,
        'role': user.role,
        'department': user.department.name if user.department else None,
    })


class StaffUserViewSet(viewsets.ModelViewSet):
    """Administrator-only staff account management."""

    serializer_class = StaffUserSerializer
    permission_classes = [IsAdmin]
    http_method_names = ['get', 'post', 'put', 'patch', 'head', 'options']

    queryset = StaffUser.objects.select_related('department').all()

    def perform_create(self, serializer):
        user = serializer.save()
        record(self.request.user, MANAGE_ACCOUNT, user.username)

    def perform_update(self, serializer):
        user = serializer.save()
        record(self.request.user, MANAGE_ACCOUNT, user.username)
