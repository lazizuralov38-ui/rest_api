from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Master(models.Model):
    name = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)
    rating = models.FloatField(default=5.0)

    def __str__(self):
        return self.name


class Order(models.Model):
    order_number = models.CharField(max_length=20)
    client_name = models.CharField(max_length=100)
    problem = models.TextField()
    

    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    master = models.ForeignKey(Master, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Order {self.order_number}"