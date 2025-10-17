from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator

# Create your models here.
class Xodim(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField(validators=[MinValueValidator(18)])
    position = models.CharField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    join_date = models.DateField(default=timezone.now(), blank=True)
    city = models.CharField(max_length=50)
    department = models.CharField(choices=[
        ("IT", "IT Department"),
        ("HR", "HR Department"),
        ("Study", "Study Departmrnt"),
        ("Sales", "Sales Department"),
    ], default="IT")


    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Xodim"
        verbose_name_plural = "Xodimlar"