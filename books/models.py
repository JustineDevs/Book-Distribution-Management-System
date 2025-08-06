from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class BookCategory(models.Model):
    """Model for book categories like Business Analytics, Python, Data Science, Math"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Book Categories"
        ordering = ['name']

    def __str__(self):
        return self.name

class Book(models.Model):
    """Model for book information including distribution expenses"""
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200, blank=True)
    author = models.CharField(max_length=200)
    publisher = models.CharField(max_length=200)
    publish_date = models.DateField()
    category = models.ForeignKey(BookCategory, on_delete=models.CASCADE, related_name='books')
    distribution_expenses = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        help_text="Distribution expenses in USD"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-publish_date', 'title']

    def __str__(self):
        return f"{self.title} by {self.author}"

    @property
    def full_title(self):
        """Returns the full title including subtitle if available"""
        if self.subtitle:
            return f"{self.title}: {self.subtitle}"
        return self.title
