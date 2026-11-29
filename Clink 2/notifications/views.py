
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Notification


@login_required
def all_notifications(request):
    user_notifications = Notification.objects.filter(
        recipient=request.user
    ).select_related(
        "sender",
        "post"
    ).order_by("-created_at")

    return render(
        request,
        "notifications.html",
        {"notifications": user_notifications}
    )



    