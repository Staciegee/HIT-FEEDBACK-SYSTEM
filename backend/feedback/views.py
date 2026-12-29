
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny

from .serializers import FeedbackCreateSerializer


class FeedbackCreateView(CreateAPIView):
    """
    Public API endpoint for submitting feedback.
    """

    serializer_class = FeedbackCreateSerializer
    permission_classes = [AllowAny]
