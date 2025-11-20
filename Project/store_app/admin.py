from django.contrib import admin

# Register your models here.

from .models import UsersModel
from .models import ProductsModel
from .models import CartModel
from .models import ReviewModel


@admin.register(ProductsModel)
class ProductsModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name','brand', 'category', 'price', 'image')  # fields to show
    search_fields = ('name', 'category')
    list_filter = ('category',)

@admin.register(UsersModel)
class UsersModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'mobile', 'address')
    search_fields = ('name', 'email')

@admin.register(CartModel)
class CartModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'product', 'quantity')
    search_fields = ('user__name', 'product__name')  # search by related fields
    list_filter = ('user',)

from .models import OrderModel

@admin.register(OrderModel)
class OrderModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'product', 'quantity','total_price', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__name', 'product__name')
    

@admin.register(ReviewModel)
class ReviewModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'product', 'rating', 'comment', 'created_at')
    list_filter = ('rating', 'product')
    search_fields = ('user__name', 'product__name')