from django.contrib import admin

from .models import Author, Book, Genre, Person, Series, Shelf

# Register your models here.

admin.site.register(Author)
admin.site.register(Book)
admin.site.register(Genre)
admin.site.register(Series)
admin.site.register(Person)
admin.site.register(Shelf)
