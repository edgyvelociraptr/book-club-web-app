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