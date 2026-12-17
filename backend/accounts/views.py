from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from audit.utils import LOGIN, record


class AuditedLoginView(TokenObtainPairView):
    """Normal JWT login that also writes a LOGIN entry in the audit log."""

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
    """Who is logged in, so the frontend can show the right screens."""
    user = request.user
    return Response({
        'username': user.username,
        'email': user.email,
        'role': user.role,
        'department': user.department.name if user.department else None,
    })