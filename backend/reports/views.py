
from datetime import timedelta

from django.db.models import Count
from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
import re
from collections import Counter
import csv
from django.http import HttpResponse
from audit.utils import EXPORT_REPORT, record

from accounts.permissions import IsManagementOrAdmin
from feedback.models import Feedback


@api_view(["GET"])
@permission_classes([IsManagementOrAdmin])
def feedback_summary(request):
    feedback = Feedback.objects.all()

    last_30_days = timezone.now() - timedelta(days=30)

    summary = {
        "total_feedback": feedback.count(),
        "last_30_days": feedback.filter(
            created_at__gte=last_30_days
        ).count(),
        "anonymous": feedback.filter(is_anonymous=True).count(),
        "identified": feedback.filter(is_anonymous=False).count(),
    }

    status_breakdown = list(
        feedback.values("status")
        .annotate(total=Count("id"))
        .order_by("status")
    )

    type_breakdown = list(
        feedback.values("feedback_type")
        .annotate(total=Count("id"))
        .order_by("feedback_type")
    )

    category_breakdown = list(
        feedback.values("submitter_category")
        .annotate(total=Count("id"))
        .order_by("submitter_category")
    )

    department_breakdown = list(
        feedback.values("department__name")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    return Response({
        "summary": summary,
        "by_status": status_breakdown,
        "by_type": type_breakdown,
        "by_submitter_category": category_breakdown,
        "by_department": department_breakdown,
    })


@api_view(["GET"])
@permission_classes([IsManagementOrAdmin])
def export_feedback_csv(request):
    feedback_records = Feedback.objects.select_related(
        "department"
    ).order_by("-created_at")

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = (
        'attachment; filename="HIT_feedback_report.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        "Reference Number",
        "Department",
        "Feedback Type",
        "Submitter Category",
        "Status",
        "Message",
        "Date Submitted",
    ])

    for feedback in feedback_records:
        writer.writerow([
            feedback.reference_number,
            feedback.department.name,
            feedback.feedback_type,
            feedback.submitter_category or "",
            feedback.status,
            feedback.message,
            feedback.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        ])

    record(request.user, EXPORT_REPORT, "HIT feedback CSV report")

    return response



@api_view(["GET"])
@permission_classes([IsManagementOrAdmin])
def recurring_concerns(request):
    stop_words = {
        "the", "and", "for", "are", "was", "were", "with",
        "this", "that", "have", "has", "had", "from", "but",
        "not", "you", "your", "our", "they", "their", "there",
        "been", "being", "can", "could", "would", "should",
        "into", "about", "after", "before", "when", "where",
        "what", "which", "who", "how", "why", "its", "it's",
        "his", "her", "them", "then", "than", "too", "very",
        "all", "any", "one", "also", "just", "some", "more",
        "such", "only", "because", "while", "each", "other",
        "through", "please", "thank", "thanks",
        "the", "a", "an", "is", "it", "in", "on", "at",
        "to", "of", "by", "as", "be", "or", "if", "we",
        "i", "me", "my", "he", "she", "do", "does", "did",
    }

    messages = Feedback.objects.values_list("message", flat=True)

    word_counts = Counter()

    for message in messages:
        words = re.findall(r"\b[a-zA-Z]{3,}\b", message.lower())

        for word in words:
            if word not in stop_words:
                word_counts[word] += 1

    concerns = [
        {"word": word, "mentions": count}
        for word, count in word_counts.most_common(15)
    ]

    return Response({
        "total_messages_analysed": Feedback.objects.count(),
        "recurring_terms": concerns,
    })

