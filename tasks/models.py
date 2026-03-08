from django.db import models
from django.db import models

PRIORITY_CHOICES = [
    ('low', 'Low'),
    ('medium', 'Medium'),
    ('high', 'High'),
]


class Task(models.Model):
    title = models.CharField(max_length=200)
    importance = models.CharField(max_length=10, choices=PRIORITY_CHOICES)
    scheduled_day = models.DateField()
    start_time = models.TimeField(null=True, blank=True)  # optional
    end_time = models.TimeField(null=True, blank=True)    # optional

    def __str__(self):
        return self.title