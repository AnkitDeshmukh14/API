from django.shortcuts import render
from .models import Emp_serializer as emp
import json
# Create your views here.

def landing(req):
    return render(req,'landing.html')

def emp_list(req):
    if req.method == 'POST':
        forms = emp()
        return render(req,'landing.html',{'froms':forms})

