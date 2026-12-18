from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout,authenticate
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets


from .models import Expense
from .serializers import ExpensesSerializer

# Create your views here.

# API

class ExpenseAPIView(viewsets.ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpensesSerializer

    def get_queryset(self):
        return Expense.objects.filter(owner = self.request.user)

    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)


# View

def login_view(request):
    if request.method == 'POST':
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

    return render(
            request, 
            "expenses/login.html"
        )

def register_view(request):
    if request.method == "POST":
        name = request.POST["name"]
        username = request.POST["username"]
        email= request.POST["email"]
        password = request.POST["password"]

        User.objects.create_user(
            first_name = name,
            last_name = "",
            username=username,
            email= email,
            password=password,
        )

        return redirect("login")

    return render(request, "expenses/register.html")


        