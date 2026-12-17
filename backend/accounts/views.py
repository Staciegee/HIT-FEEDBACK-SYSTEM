from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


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