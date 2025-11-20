# store_app/models.py
from django.db import models

class UsersModel(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=100)
    mobile=models.IntegerField()
    address=models.CharField(max_length=100)

    
    def __str__(self):
        return self.email

class ProductsModel(models.Model):
    name = models.CharField(max_length=255)
    brand = models.CharField(max_length=100,default="Unknown")
    category = models.CharField(max_length=50) 
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    
    def __str__(self):
        return self.name


class CartModel(models.Model):
    user = models.ForeignKey(UsersModel, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductsModel, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.product.name}"

    def total_price(self):
        return self.product.price * self.quantity


class OrderModel(models.Model):
    user = models.ForeignKey(UsersModel, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductsModel, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)
    
    
class ReviewModel(models.Model):
    user = models.ForeignKey(UsersModel, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductsModel, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(default=5)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)



