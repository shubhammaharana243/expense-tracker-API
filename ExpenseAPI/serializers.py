from rest_framework import serializers
from .models import Expense

class ExpensesSerializer(serializers.ModelSerializer):

    class Meta:
        model = Expense
        fields = [
            'exp_id',
            'amount',
            'category',
            'description',
            'date'
        ]
        read_only_fields = ['exp_id', 'date']