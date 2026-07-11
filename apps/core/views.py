from django.http import HttpResponse
from django.shortcuts import render

from .models import Book, Shelf


def books(request):
    shelves = Shelf.objects.prefetch_related("books")
    unshelved_books = Book.objects.filter(shelf__isnull=True)

    return render(
        request,
        "core/index.html",
        {"shelves": shelves, "unshelved_books": unshelved_books},
    )


def book_detail(request, book_id):
    return HttpResponse(f"<body>You're looking at book {book_id} </body>")


def authors(request):
    return HttpResponse("<body>This should be a list of authors.</body>")


def author_detail(request, author_id):
    return HttpResponse(f"<body>You're looking at author {author_id} </body>")


def genres(request):
    return HttpResponse("<body>This should be a list of genres.</body>")


def genre_detail(request, genre_id):
    return HttpResponse(f"<body>You're looking at genre {genre_id} </body>")


def shelves(request):
    return HttpResponse("<body>This should be a list of shelves.</body>")


def shelf_detail(request, shelf_id):
    return HttpResponse(f"<body>You're looking at shelf_detail {shelf_id} </body>")


def loan(request, book_id):
    return HttpResponse(f"<body>Loan out book {book_id} </body>")


def add_book(request):
    return render(
        request,
        "core/add_book.html",
    )
