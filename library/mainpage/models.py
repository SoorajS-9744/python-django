from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from datetime import date


# Create your models here.


class booklist(models.Model):
    book_name = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    pub_date = models.DateField()
    rate = models.DecimalField(max_digits=10, decimal_places=2, validators=[
                               MinValueValidator(10, message='price must be greater than 10 rupees')])

    def clean(self):
        if self.pub_date > date.today():
            raise ValidationError("Published date cannot be in the future!")
