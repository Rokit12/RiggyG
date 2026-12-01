from datetime import datetime, timezone, timedelta

from django.conf import settings
from django.shortcuts import render

from .models import Milestone, Pledge, RoadStep

EAT = timezone(timedelta(hours=3))


def election_day():
    """Polling day from settings (ISO date), opening at 6am East Africa Time."""
    d = datetime.fromisoformat(settings.ELECTION_DATE)
    return d.replace(hour=6, tzinfo=EAT)


def home(request):
    target = election_day()
    days_left = max(0, (target - datetime.now(EAT)).days)
    return render(request, "campaign/home.html", {
        "pledges": Pledge.objects.filter(published=True),
        "milestones": Milestone.objects.all(),
        "steps": RoadStep.objects.all(),
        "election": target,
        "election_iso": target.isoformat(),
        "days_left": days_left,
    })
