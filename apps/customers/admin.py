from django.contrib import admin
from customers.models import Customer

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'industry_type', 'approved_for_public_display', 'is_active', 'display_order']
    list_filter = ['industry_type', 'approved_for_public_display', 'is_active']
    list_editable = ['approved_for_public_display', 'is_active', 'display_order']
