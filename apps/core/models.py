from django.db import models


class Author(models.Model):
    """The author."""

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["first_names", "surname"], name="uq_first_name_surname"
            )
        ]

    first_names = models.CharField()
    surname = models.CharField()

    creation_date = models.DateTimeField(auto_now_add=True)

    # Properties
    @property
    def display_name(self) -> str:
        """Return formatted name: 'Surname, First Name'."""
        return f"{self.surname}, {self.first_names}"

    def __str__(self):
        return self.display_name


class Genre(models.Model):
    """Available genres."""

    name = models.CharField(unique=True)
    creation_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Series(models.Model):
    """The series a book might be attached to."""

    name = models.CharField(unique=True)
    creation_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Person(models.Model):
    """People I have loaned books too."""

    name = models.CharField(unique=True)
    creation_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Loan(models.Model):
    """A loan record."""

    book = models.ForeignKey("Book", on_delete=models.CASCADE)
    person = models.ForeignKey(Person, on_delete=models.CASCADE)

    loaned_at = models.DateTimeField(auto_now_add=True)
    returned_at = models.DateTimeField(null=True, blank=True)
    creation_date = models.DateTimeField(auto_now_add=True)


class Shelf(models.Model):
    """The shelf the book is on."""

    name = models.CharField(unique=True)
    creation_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    """The individual books."""

    class ReadStatusChoices(models.TextChoices):
        """Available options for a books reading status."""

        UNREAD = "unread"
        READING = "reading"
        READ = "read"
        DROPPED = "dropped"

    class FormatChoices(models.TextChoices):
        """Available book formats."""

        HARDCOVER = "HC", "Hardcover"
        PAPERBACK = "PB", "Paperback"
        EBOOK = "EB", "eBook"

    title = models.CharField()
    subtitle = models.CharField(null=True, blank=True)
    volume = models.CharField(null=True, blank=True)
    edition = models.CharField(null=True, blank=True)

    authors = models.ManyToManyField(Author)
    genres = models.ManyToManyField(Genre, blank=True)

    series = models.ForeignKey(
        Series,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    publisher = models.CharField(null=True, blank=True)
    published_date = models.DateField(null=True, blank=True)

    shelf = models.ForeignKey(
        Shelf,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    read_status = models.CharField(
        choices=ReadStatusChoices,
        default=ReadStatusChoices.UNREAD,
    )

    book_format = models.CharField(
        choices=FormatChoices,
        null=True,
        blank=True,
    )

    loans = models.ManyToManyField(Person, through=Loan, blank=True)

    notes = (models.TextField(null=True, blank=True),)

    creation_date = models.DateTimeField(auto_now_add=True)
    reading_date = models.DateTimeField(null=True, blank=True)
    read_date = models.DateTimeField(null=True, blank=True)
    dropped_date = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        string = self.title
        string = f"{string}: {self.subtitle}" if self.subtitle else string
        string = f"{string}, by {self.authors.first()}"

        return string
