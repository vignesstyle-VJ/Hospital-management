from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('add-doctor/', views.add_doctor, name='add_doctor'),

    path('add-patient/', views.add_patient, name='add_patient'),

    path('add-appointment/', views.add_appointment, name='add_appointment'),
]