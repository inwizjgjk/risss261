from django.db import models
from datetime import date

class Worker(models.Model):
    name = models.CharField(max_length=25, blank=False)
    surname = models.CharField(max_length=50, blank=False)
    salary = models.IntegerField(default=0)

    def __str__(self):
        return f'{self.surname} {self.name}'

class Client(models.Model):
    surname = models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    patronymic = models.CharField(max_length=50, blank=True)
    birth_date = models.DateField()

    def __str__(self):
        return f'{self.surname} {self.name}'

    # Эта функция автоматически считает возраст клиента
    @property
    def age(self):
        today = date.today()
        return today.year - self.birth_date.year - ((today.month, today.day) < (self.birth_date.month, self.birth_date.day))