from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout,authenticate
from django.contrib.auth.decorators import login_required

from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from rest_framework.authtoken.models import Token


from .models import Expense
from .serializers import ExpensesSerializer

# Create your views here.

# API
class ExpenseAPIView(viewsets.ModelViewSet):

    permission_classes = [IsAuthenticated]
    authentication_classes= [TokenAuthentication, SessionAuthentication]

    queryset = Expense.objects.all()
    serializer_class = ExpensesSerializer

    def get_queryset(self):
        return Expense.objects.filter(owner = self.request.user)

    def perform_create(self, serializer):
        return serializer.save(owner=self.request.user)
    
    def get_object(self):
        return get_object_or_404(
            Expense,
            owner=self.request.user,
            exp_id=self.kwargs['pk']
        )

# User Login & Token Generation API

class LoginAPIView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)

        if user:
            token, created = Token.objects.get_or_create(user=user)

            return Response({
                "message":"Login succesfull",
                "token":token.key
            })

        return Response({
            'error': 'Invalid credentials'
        }, status=400)

# View

def login_view(request):
    if request.method == 'POST':
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            return redirect("token")
        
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

@login_required()
def token_view(request):
    token, created = Token.objects.get_or_create(user=request.user)
    
    return render(request, "expenses/token.html", {
        "name":request.user.first_name,
        "token":token
    })


# DO Exception handling