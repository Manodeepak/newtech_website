from django.urls import path
from customers import views

app_name = 'customers'

urlpatterns = [
    path('customers/', views.customers, name='customers'),
]
