from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator, MaxLengthValidator

class Calculation(models.Model):
    input1 = models.DecimalField(max_digits=19, decimal_places=10, default=0)
    input2 = models.DecimalField(max_digits=19, decimal_places=10, default=0)
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division'),
    ], default='add')
    result = models.DecimalField(max_digits=19, decimal_places=10, blank=True, null=True)
    error = models.CharField(max_length=255, blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.input1} {self.operation} {self.input2} = {self.result}"

    def save(self, *args, **kwargs):
        try:
            if self.operation == 'add':
                self.result = self.input1 + self.input2
            elif self.operation == 'subtract':
                self.result = self.input1 - self.input2
            elif self.operation == 'multiply':
                self.result = self.input1 * self.input2
            elif self.operation == 'divide':
                if self.input2 == 0:
                    raise ValueError("Division by zero is not allowed.")
                self.result = self.input1 / self.input2
            self.error = None
        except ValueError as e:
            self.result = None
            self.error = str(e)
        super().save(*args, **kwargs)