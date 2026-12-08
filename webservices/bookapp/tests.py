from django.test import TestCase
from datetime import timedelta
from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Book
from .models import Meeting
from .models import Proposal
from .models import Vote

# Create your tests here.
User = get_user_model

class BookClubTests(TestCase):
    def setUp(self):
        self.member = User.objects.create_user("member", password="pw-12345-x")
        book = Book.objects.create(title="Of Jade & Dragons", author="Amber Chen", pageCount="466")
        self.proposal = Proposal.objects.create(book=book, proposed_by=self.member)

