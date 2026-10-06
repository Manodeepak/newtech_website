from django.urls import path
from core import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('legal/privacy-policy/', views.privacy_policy, name='privacy_policy'),
    path('legal/terms/', views.terms, name='terms'),
]
