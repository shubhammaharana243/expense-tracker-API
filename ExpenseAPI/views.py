from django.shortcuts import render
from django.contrib.auth.models import User

from rest_framework import viewsets


from .models import Expense
from .serializers import ExpensesSerializer

# Create your views here.

class ExpenseAPIView(viewsets.ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpensesSerializer

    def get_queryset(self):
        return Expense.objects.filter(owner = self.request.user)

    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)
