from django.db import models
from django_filters.rest_framework import DjangoFilterBackend


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return  self.name

class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag, related_name='products', blank=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True,null=True)  # Название поля должно совпадать с сериализатором
    price = models.DecimalField(decimal_places=2, max_digits=10)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
