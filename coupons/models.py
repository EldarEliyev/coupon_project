from django.db import models


class Coupon(models.Model):
    store_name = models.CharField(max_length=100)
    discount_rate = models.CharField(max_length=50)
    code = models.CharField(max_length=50)
    description = models.TextField()
    expiry_date = models.CharField(max_length=100)
    link = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.store_name} - {self.code}"


        