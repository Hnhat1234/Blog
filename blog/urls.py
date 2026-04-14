from django.urls import path
from . import views

urlpatterns = [
    path('', views.Details, name='detail'),           
    path('<int:id>/', views.Read, name='read'),
]
