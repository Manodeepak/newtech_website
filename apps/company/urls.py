from django.urls import path
from company import views

app_name = 'company'

urlpatterns = [
    path('about/', views.about, name='about'),
    path('group-companies/', views.group_companies, name='group_companies'),
]
