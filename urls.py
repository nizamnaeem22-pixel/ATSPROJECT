from django.urls import path
from app1.views import task1
urlpatterns = [
    path('all/',task1, name="task1"),
]