from django.urls import path
from custom_admin import views

app_name = 'custom_admin'

urlpatterns = [
    path('cms/login/', views.cms_login, name='login'),
    path('cms/logout/', views.cms_logout, name='logout'),
    path('cms/', views.cms_dashboard, name='dashboard'),
    path('cms/enquiries/', views.cms_enquiries, name='enquiries'),
    path('cms/enquiries/<int:pk>/status/', views.cms_enquiry_status, name='enquiry_status'),
    path('cms/applications/', views.cms_applications, name='applications'),
    path('cms/applications/<int:pk>/status/', views.cms_application_status, name='application_status'),
    path('cms/products/', views.cms_products, name='products'),
    path('cms/products/<int:pk>/toggle/', views.cms_product_toggle, name='product_toggle'),
    path('cms/statistics/', views.cms_statistics, name='statistics'),
]
