from django.urls import path
from . import views

urlpatterns = [
    path('', views.complaint_list, name='complaint-list'),
]
