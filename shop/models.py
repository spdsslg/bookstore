from django.contrib.auth.models import User, AbstractUser
from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(null=True, blank=True)
    genres = models.ManyToManyField(Genre, related_name='books')
    authors = models.ManyToManyField(Author, related_name='books')

class Edition(models.Model):
    book_id = models.ForeignKey(Book, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField(default=0)
    isbn_number = models.CharField(max_length=13, unique=True)
    cover_url = models.URLField(null=True, blank=True)

class Genre(models.Model):
    name = models.CharField(max_length=150, unique=True)

class Author(models.Model):
    name = models.CharField(max_length=150)
    surname = models.CharField(max_length=150)

class Country(models.Model):
    name = models.CharField(max_length=100, unique=True)


class User(AbstractUser):
    #AbstractUser already includes many fields like date_joined, is_active, password and so on
    email = models.EmailField(unique=True)
    #redefine to make non-optional
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)

    REQUIRED_FIELDS = ['email', 'first_name', 'last_name']

class Order(models.Model):
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    edition_id = models.ManyToManyField(Edition, related_name='orders')
    country_id = models.ForeignKey(Country, on_delete=models.CASCADE)
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=100)
    house_number = models.CharField(max_length=20)
    apartment_number = models.CharField(max_length=20, null=True, blank=True)
    postal_code = models.CharField(max_length=20)
    placed_on = models.DateTimeField()
    delivered_on = models.DateTimeField()




