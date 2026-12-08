from django.contrib import admin
from .models import Book
from .models import Proposal
from .models import Vote

# Register your models here.

class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'pageCount')
    search_fields = ('title', 'author')
    list_filter = ('pageCount', 'author')
    fields = ('title', 'author', 'pageCount')

class ProposalAdmin(admin.Proposal):
    list_display = ("book", "proposed_by", "status", "created_at")
    list_filter = ("status",)
    