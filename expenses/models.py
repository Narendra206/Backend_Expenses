from django.db import models

# Create your models here.

class Expense(models.Model):
    title = models.CharField(max_length=200)
    amount = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
