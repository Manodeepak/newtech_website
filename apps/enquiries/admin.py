from django.contrib import admin
from enquiries.models import ContactEnquiry

@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'company_name', 'email', 'phone', 'subject', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'company_name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']
