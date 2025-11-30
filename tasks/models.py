from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import date

class Task(models.Model):
    title = models.CharField(max_length=200)
    due_date = models.DateField(default=date.today)
    estimated_hours = models.FloatField(
        default=1.0,
        validators=[MinValueValidator(0.1)]
    )
    importance = models.IntegerField(
        default=5,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(10)
        ]
    )
    dependencies = models.JSONField(default=list, blank=True)
    score = models.FloatField(default=0.0, editable=False)
    
    def __str__(self):
        return self.title