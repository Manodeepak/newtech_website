from django.contrib import admin
from quality.models import QualityPolicy, Certification, QualityEquipment

@admin.register(QualityPolicy)
class QualityPolicyAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'updated_at']

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ['name', 'certificate_number', 'issuing_organization', 'is_active']

@admin.register(QualityEquipment)
class QualityEquipmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'display_order', 'is_active']
