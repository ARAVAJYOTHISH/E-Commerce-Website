from django.db import models

class Order(models.Model):
    customer = models.CharField(max_length=30)
    product = models.CharField(max_length=30)
    quantity = models.IntegerField()
    price = models.FloatField()
    address = models.TextField()
    phone = models.CharField(max_length=10)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer