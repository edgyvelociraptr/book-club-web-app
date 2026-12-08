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

class Proposal(models.Model):
    class Status(models.TextChoices):
        OPEN = "open", "Open"
        WINNER = "winner", "Winner"
        ClOSED = "closed", "Closed"

    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    proposed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.OPEN)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.book.title} ({self.get_status_display()})"

class Vote(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="votes")
    proposal = models.ForeignKey(Proposal, on_delete=models.CASCADE, related_name="votes")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "proposal"], name="one_vote_per_user")
        ]

    def __str__(self):
        return f"{self.user} -> {self.proposal}"

class Meeting(models.Model):
    date = models.DateTimeField()
    location = models.CharField(max_length=100)
    host = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ["date"]

    def __str__(self):
        return f"{self.date:%Y-%m-%d} at {self.location}"

