from django.contrib import admin

from facilities.models import FacilityArea, GalleryImage


class GalleryImageInline(admin.TabularInline):
    model = GalleryImage
    extra = 1
    fields = ['title', 'category_tag', 'image', 'description', 'display_order', 'is_active']


@admin.register(FacilityArea)
class FacilityAreaAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'display_order', 'is_active', 'has_cover_image']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [GalleryImageInline]

    @admin.display(boolean=True, description='Cover image')
    def has_cover_image(self, obj):
        return bool(obj.cover_image)


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'category_tag', 'facility_area', 'display_order', 'is_active', 'has_image']
    list_filter = ['category_tag', 'facility_area', 'is_active']
    search_fields = ['title', 'description']
    fields = ['facility_area', 'title', 'category_tag', 'image', 'description', 'display_order', 'is_active']

    @admin.display(boolean=True, description='Image uploaded')
    def has_image(self, obj):
        return bool(obj.image)
