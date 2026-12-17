from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ExpenseAPIView

route = DefaultRouter()

route.register(
    'expenses',
    ExpenseAPIView,
    basename='expenses'
)

urlpatterns = [
    path('api/', include(route.urls)),
]
