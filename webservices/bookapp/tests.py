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
from django.utils.html import escape

# Create your tests here.
User = get_user_model()

class BookClubTests(TestCase):
    def setUp(self):
        self.member = User.objects.create_user("member", password="pw-12345-x")
        book = Book.objects.create(title="Of Jade & Dragons", author="Amber Chen", pageCount="466")
        self.proposal = Proposal.objects.create(book=book, proposed_by=self.member)

class VotingTests(BookClubTests):
    def test_member_can_vote(self):
        self.client.force_login(self.member)
        self.client.post(reverse("vote", args=[self.proposal.pk]))
        self.assertEqual(Vote.objects.filter(proposal=self.proposal).count(), 1)

    def test_member_can_vote_only_once(self):
        self.client.force_login(self.member)
        url = reverse("vote", args=[self.proposal.pk])
        self.client.post(url)
        self.client.post(url)
        self.assertEqual(Vote.objects.filter(proposal=self.proposal).count(), 1)

    def test_cannot_vote_on_completed_proposal(self):
        self.proposal.status = Proposal.Status.WINNER
        self.proposal.save()
        self.client.force_login(self.member)
        response = self.client.post(reverse("vote", args=[self.proposal.pk]))
        self.assertEqual(response.status_code, 404)
        self.assertEqual(Vote.objects.count(), 0)

    def test_anonymous_vote_is_rejected(self):
        response = self.client.post(reverse("vote", args=[self.proposal.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Vote.objects.count(), 0)

class ProposeTests(BookClubTests):
    def test_member_can_propose_a_book(self):
        self.client.force_login(self.member)
        self.client.post(
            reverse("propose"),
            {"title": "The Unicorn Hunters", "author": "Katherine Arden", "pageCount": 368},
        )
        self.assertTrue(Book.objects.filter(title="The Unicorn Hunters").exists())
        self.assertTrue(Proposal.objects.filter(book__title="The Unicorn Hunters", proposed_by=self.member).exists())

    def test_zero_page_count_is_rejected(self):
        self.client.force_login(self.member)
        response = self.client.post(reverse("propose"), {"title": "Twilight", "author": "Stephanie Meyer", "pageCount": 0})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Book.objects.count(), 1)

class HomePageTests(BookClubTests):
    def test_home_shows_current_book(self):
        self.proposal.status = Proposal.Status.WINNER
        self.proposal.save()
        self.client.force_login(self.member)
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Of Jade &amp; Dragons")

    def test_home_shows_next_meeting(self):
        Meeting.objects.create(
            date=timezone.now() + timedelta(days=3), location="Omaha Central Library"
        )
        self.client.force_login(self.member)
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Omaha Central Library")

class SecurityTests(BookClubTests):
    def test_wrong_password_is_rejected(self):
        ok = self.client.login(username="member", password="wrong")
        self.assertFalse(ok)

    def test_anonymous_user_is_redirected_from_home(self):
        response = self.client.get(reverse("home"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('home')}")

    def test_script_in_title_is_escaped(self):
        self.client.force_login(self.member)
        self.client.post(
            reverse("propose"),
            {"title": "<script>alert(1)</script>", "author": "A", "pageCount": 10},
        )
        response = self.client.get(reverse("proposals"))
        self.assertNotContains(response, "<script>alert(1)</script>")
        self.assertContains(response, "&lt;script&gt;alert(1)&lt;/script&gt;")