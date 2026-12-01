from django.db import models


class Pledge(models.Model):
    ICONS = [
        ("edu", "Education"),
        ("health", "Health"),
        ("house", "Housing"),
        ("pay", "Payslip"),
        ("debt", "Debt"),
        ("sec", "Security"),
        ("farm", "Farming"),
    ]
    icon = models.CharField(max_length=10, choices=ICONS)
    title = models.CharField(max_length=120)
    summary = models.TextField()
    order = models.PositiveIntegerField(default=0)
    published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class Milestone(models.Model):
    when = models.CharField("Date label", max_length=30, help_text="e.g. 2017 or Sep 2025")
    text = models.CharField(max_length=200)
    highlight = models.BooleanField(default=False, help_text="Show with a red marker")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.when}: {self.text}"


class RoadStep(models.Model):
    when = models.CharField(max_length=30)
    text = models.CharField(max_length=200)
    current = models.BooleanField(default=False, help_text="Mark as the current stage")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "road to August step"

    def __str__(self):
        return f"{self.when}: {self.text}"
