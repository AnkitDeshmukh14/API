from  django import forms 
from .models import Emp_serializer

class emp_datas(forms.ModelForm):
    class Meta:
        model = Emp_serializer
        fields = '__all__'
