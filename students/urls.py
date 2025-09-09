from django.urls import path
from .views import StudentsView, DoWithPk

urlpatterns = [
    path('api/students/',StudentsView.as_view()),
    path('api/students/<int:pk>/', DoWithPk.as_view())
]
