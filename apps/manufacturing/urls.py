from django.urls import path
from manufacturing import views

app_name = 'manufacturing'

urlpatterns = [
    path('manufacturing/', views.manufacturing, name='manufacturing'),
    path('manufacturing/plants/', views.plants, name='plants'),
    path('manufacturing/machinery/', views.machinery, name='machinery'),
]
