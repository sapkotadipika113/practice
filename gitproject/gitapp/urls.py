from django.urls import path
from gitapp.views import *

urlpatterns = [
    path('',indexpage,name='index'),
]