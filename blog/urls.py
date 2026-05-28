from django.urls import path
from . import views

urlpatterns = [
    path('', views.details, name='detail'),
    path('<int:id>/', views.read, name='read'),
]
