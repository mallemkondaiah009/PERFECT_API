from django.urls import path
from .views import DisplayEmployees, DisplayById

urlpatterns = [
    path('api/v1/employees/',DisplayEmployees),
    path('api/v1/employee/<int:pk>/', DisplayById)
]
