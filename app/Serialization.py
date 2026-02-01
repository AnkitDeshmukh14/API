from rest_framework import serializers
from .models import Emp_serializer

class emp_data(serializers.ModelSerializer):
    class Meta:
        model = Emp_serializer
        fields = '__all__'