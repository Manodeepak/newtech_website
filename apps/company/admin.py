from django.contrib import admin
from company.models import CompanyProfile, CompanyStatistic, GroupCompany, Milestone

@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'tagline', 'certification_label', 'is_active', 'updated_at']

@admin.register(CompanyStatistic)
class CompanyStatisticAdmin(admin.ModelAdmin):
    list_display = ['title', 'value', 'suffix', 'display_order', 'is_active']
    list_editable = ['value', 'suffix', 'display_order', 'is_active']

@admin.register(GroupCompany)
class GroupCompanyAdmin(admin.ModelAdmin):
    list_display = ['name', 'business_focus', 'display_order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Milestone)
class MilestoneAdmin(admin.ModelAdmin):
    list_display = ['year', 'title', 'display_order', 'is_active']
    list_editable = ['display_order', 'is_active']
