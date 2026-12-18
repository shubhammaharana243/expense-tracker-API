from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ExpenseAPIView, login_view, register_view

route = DefaultRouter()

route.register(
    'expenses',
    ExpenseAPIView,
    basename='expenses'
)

urlpatterns = [
    path('api/', include(route.urls)),
    path('login', login_view, name="login"),
    path('register/', register_view, name="register"),
]
