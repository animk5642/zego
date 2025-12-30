from django.urls import path
from . import views

urlpatterns = [
    path('',views.home),
  
    path('register/', views.home, name='register'),
    path('login/',views.login,name='login')
]
