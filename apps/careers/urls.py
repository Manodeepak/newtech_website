from django.urls import path
from careers import views

app_name = 'careers'

urlpatterns = [
    path('careers/', views.careers, name='careers'),
    path('careers/<slug:slug>/', views.job_detail, name='job_detail'),
    path('careers/apply/<int:job_id>/', views.apply_job, name='apply_job'),
]
