from django.shortcuts import render,  get_object_or_404
from .models import Book


def index(request):
    book = Book.objects.all()
    return render(request, "index.html", {'books':book})


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')



def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'book_detail.html', {'book': book})

