from django.db import models

# Create your models here.
from django.db import models
from django.core.exceptions import ValidationError

class BookRecord(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    isbn = models.CharField(max_length=13, unique=True)
    published_date = models.DateField()
    genre = models.CharField(max_length=100)
    date_added = models.DateTimeField(auto_now_add=True)

    def clean(self):
        # Validation to ensure required fields are filled
        if not self.title or not self.author or not self.isbn:
            raise ValidationError("Title, Author, and ISBN are required fields.")

    def __str__(self):
        return f"{self.title} by {self.author}"

