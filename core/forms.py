from django import forms
from .models import Xodim

class XodimForm(forms.ModelForm):
    class Meta:
        model = Xodim
        fields = ['name', 'position', 'age', 'salary', 'city', 'join_date', 'department']