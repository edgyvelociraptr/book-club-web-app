from datetime import timedelta
from django.utils import timezone
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from bookapp.models import Book
from bookapp.models import Meeting
from bookapp.models import Proposal
from bookapp.models import Vote

User = get_user_model()
DEMO_PASSWORD = "BookAppDemo123"

class Command(BaseCommand):
    help = "Create accounts, proposals, votes, and meetings to demonstrate this application"
    def handle(self, *args, **options):
        admin, created = User.objects.get_or_create(
            username = "demoAdmin", defaults={"is_staff":True, "is_superuser":True}
        )

        if created:
            admin.set_password(DEMO_PASSWORD)
            admin.save()

        members = []

        for name in ("Mikayla", "Cayley", "Kate"):
            user, created = User.objects.get_or_create(username=name)
            if created:
                user.set_password(DEMO_PASSWORD)
                user.save()
            members.append(user)

        picks = [
            ("Vine of Hearts", "Julie Soto", 448, members[0]),
            ("Good Spirits", "B.K. Borison", 371, members[1]),
            ("Voidwalker", "S.A. MacLean", 592, members[2]),
        ]

        proposals = []
        for title, author, pages, proposer in picks:
            book = Book.objects.filter(title=title, author=author).first()
            if book is None:
                book = Book.objects.create(title=title, author=author, pageCount=pages)
            proposal = Proposal.objects.filter(book=book, status=Proposal.Status.OPEN).first()
            if proposal is None:
                proposal = Proposal.objects.create(book=book, proposed_by=proposer)
            proposals.append(proposal)

        for voter, proposal in [
            (members[0], proposals[1]),
            (members[1], proposals[1]),
            (members[2], proposals[0]),
        ]:
            Vote.objects.get_or_create(user=voter, proposal=proposal)

        if not Meeting.objects.filter(date__gte=timezone.now()).exists():
            Meeting.objects.create(
                date=timezone.now() + timedelta(days=7),
                location="Omaha Central Lbrary",
                host=members[1],
            )

        self.stdout.write(self.style.SUCCESS(
            f"Demo is ready. Accounts: demoAdmin, Mikayla, Cayley, Kate. Password: {DEMO_PASSWORD}"
        ))