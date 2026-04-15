from django.contrib import admin
from .product import Product
from .category import Category
from .customer import Customer
from .order import Order

# Register your models here.
class Categoryinfo(admin.ModelAdmin):
    list_display=['name']

class Productinfo(admin.ModelAdmin):
    list_display=['name','category','price']

class Customerinfo(admin.ModelAdmin):
    list_display=['first_name','last_name','email','mobile']

class Orderinfo(admin.ModelAdmin):
    list_display=['customer','product','quantity','price','address','phone','date']
admin.site.register(Product, Productinfo)
admin.site.register(Category, Categoryinfo)
admin.site.register(Customer, Customerinfo)
admin.site.register(Order, Orderinfo)
