from django.db import models
from django.core.validators import MinValueValidator
from django.conf import settings

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    pageCount = models.PositiveIntegerField(validators=[MinValueValidator(1)])

    def __str__(self):
        return f"{self.title} by {self.author}"

class Proposal(models.model):
    class Status(models.TextChoices):
        OPEN = "open", "Open"
        WINNER = "winner", "Winner"
        ClOSED = "closed", "Closed"

    def __str__(self):
        return

class Vote(models.Model):

    def __str__(self):
        return

