from django.urls import path
from quality import views

app_name = 'quality'

urlpatterns = [
    path('quality/', views.quality, name='quality'),
]
