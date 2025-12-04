from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    created_date = models.DateField(auto_now_add=True)


    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class Category(models.Model):
    category_image = models.ImageField(upload_to='cat_images/')
    category_name = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    sub_category_name = models.CharField(max_length=20)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.category}, {self.sub_category_name}'


class Product(models.Model):
    sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    price = models.DecimalField(max_length=10, decimal_places=2)
    article_number = models.PositiveSmallIntegerField(unique=True)
    description = models.TextField()
    video = models.FileField(upload_to='product_videos/')
    created_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.product_name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='product_images/')

    def __str__(self):
        return f'{self.product}, {self.image}'






