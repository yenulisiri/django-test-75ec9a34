from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operation', 'result', 'error', 'timestamp']
        read_only_fields = ['id', 'result', 'error', 'timestamp']

    def validate(self, data):
        if not isinstance(data['input1'], (int, float)):
            raise serializers.ValidationError({"input1": "Must be a number"})
        if not isinstance(data['input2'], (int, float)):
            raise serializers.ValidationError({"input2": "Must be a number"})
        return data