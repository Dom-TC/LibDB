"""URL configuration for core app."""

from django.urls import path

from . import views

app_name = "core"
urlpatterns = [
    path("", views.books, name="books"),
    path("book/<int:book_id>/", views.book_detail, name="book_detail"),
    path("authors/", views.authors, name="authors"),
    path("author/<int:author_id>/", views.author_detail, name="author_detail"),
    path("genres/", views.genres, name="genres"),
    path("genre/<int:genre_id>/", views.genre_detail, name="genre_detail"),
    path("shelves/", views.shelves, name="shelves"),
    path("shelf/<int:shelf>/", views.shelf_detail, name="shelf_detail"),
    path("loan/<int:book_id>", views.loan, name="loan"),
    path("book/add/", views.add_book, name="add_book"),
]
