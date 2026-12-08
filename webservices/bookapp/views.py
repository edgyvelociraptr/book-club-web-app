from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Book
from .serializers import BookSerializer
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Meeting
from .models import Proposal
from .models import Vote
from django.contrib import messages
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import BookForm

# Create your views here.
@api_view(['GET'])
def rest_get_book(request, book_id):
    try:
        book = Book.objects.get(pk=book_id)
        serializer = BookSerializer(book)
        return Response(serializer.data)
    except Book.DoesNotExist:
        return Response({'error': 'Book not found.'}, status=status.HTTP_404_NOT_FOUND)

@login_required
def home(request):
    current = (
        Proposal.objects.filter(status=Proposal.Status.WINNER)
        .select_related("book")
        .order_by("-id")
        .first()
    )
    next_meeting = Meeting.objects.filter(date__gte=timezone.now()).first()
    return render(
        request, "bookapp/home.html", {"current": current, "next_meeting": next_meeting},
    )

@login_required
def proposal_list(request):
    proposals = (
        Proposal.objects.filter(status=Proposal.Status.OPEN)
        .select_related("book", "proposed_by")
        .annotate(vote_count=Count("votes"))
        .order_by("-vote_count", "created_at")
    )
    voted_ids = set(
        Vote.objects.filter(
            user=request.user, proposal__status=Proposal.Status.OPEN
        ).values_list("proposal_id", flat=True)
    )
    return render(
        request, "bookapp/proposals.html", {"proposals": proposals, "voted_ids": voted_ids},
    )

@login_required
def propose(request):
    form = BookForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        book = form.save()
        Proposal.objects.create(book=book, proposed_by=request.user)
        messages.success(request, f"Proposed {book.title}.")
        return redirect("proposals")
    return render(request, "bookapp/propose.html", {"form": form})

@login_required
@require_POST
def vote(request, proposal_id):
    proposal = get_object_or_404(
        Proposal, pk=proposal_id, status=Proposal.Status.OPEN
    )
    _, created = Vote.objects.get_or_create(user=request.user, proposal=proposal)
    if created:
        messages.success(request, f"Your vot for {proposal.book.title} was recorded")
    else:
        messages.info(request, "You have already submitted a vote for that book.")
    return redirect("proposals")
