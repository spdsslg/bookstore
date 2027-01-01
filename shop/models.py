from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class Genre(models.Model):
    """
    Defines the genres of books
    """
    name = models.CharField(max_length=150, unique=True)

class Author(models.Model):
    """
    Defines the authors of books
    """
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)

class Book(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(null=True, blank=True)
    genres = models.ManyToManyField(Genre, related_name='books')
    authors = models.ManyToManyField(Author, related_name='books')

class Edition(models.Model):
    """
    Book can have several editions with different isbn, price, etc.
    """
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField(default=0)
    isbn_number = models.CharField(max_length=13, unique=True)
    cover_url = models.URLField(null=True, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(price__gt=0), name='check_edition_price'),
        ]

class Country(models.Model):
    name = models.CharField(max_length=100, unique=True)

#AbstractUser already includes many fields like date_joined, is_active, password and so on
class User(AbstractUser):
    """
    Custom User model for authentication.
    first_name and last_name are required.
    When user deltes its account, its orders are preserved but personal data is anonymised
    username is free to use after account deletion
    """
    email = models.EmailField(unique=True)
    #redefine to make non-optional
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)

    REQUIRED_FIELDS = ['email', 'first_name', 'last_name']

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    edition = models.ManyToManyField(Edition, through='OrderEdition', related_name='orders')
    country = models.ForeignKey(Country, on_delete=models.PROTECT)
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=100)
    house_number = models.CharField(max_length=20)
    apartment_number = models.CharField(max_length=20, null=True, blank=True)
    postal_code = models.CharField(max_length=20)
    placed_on = models.DateTimeField()
    delivered_on = models.DateTimeField()

class OrderEdition(models.Model):
    """
    Junction table with additional info on price at the time of order and quantity of purchased exemplars.
    """
    edition = models.ForeignKey(Edition, on_delete=models.PROTECT, related_name='order_items')
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['edition', 'order'], name='unique_order_edition'),
            models.CheckConstraint(condition=models.Q(unit_price__gt=0), name='check_order_edition_price'),
            models.CheckConstraint(condition=models.Q(quantity__gt=0), name='check_order_edition_quantity'),
        ]




