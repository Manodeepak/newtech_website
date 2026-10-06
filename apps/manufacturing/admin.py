from django.contrib import admin
from manufacturing.models import Plant, MachineCategory, Machine

@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    list_display = ['plant_number', 'name', 'location', 'status', 'display_order', 'is_active']
    list_filter = ['location', 'is_active']
    search_fields = ['plant_number', 'name', 'location', 'plot_no', 'capabilities']

@admin.register(MachineCategory)
class MachineCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'display_order']
    search_fields = ['name', 'description']

@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'count_note', 'is_special_machine', 'is_active', 'display_order']
    list_filter = ['category', 'is_special_machine', 'is_active']
    search_fields = ['name', 'technical_specs', 'count_note']
