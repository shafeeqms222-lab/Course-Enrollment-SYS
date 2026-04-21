from django.contrib import admin
from django.urls import path,include

from course_app1 import views

urlpatterns = [
    path('', views.home),
    path('login/',views.login, name='user_login'),
    path('register/',views.register, name='user_register'),
]
