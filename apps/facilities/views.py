from django.shortcuts import render

from facilities.models import FacilityArea, GalleryImage


def _resolve_gallery_image_url(gallery_image):
    if gallery_image.image:
        return gallery_image.image.url
    if gallery_image.facility_area_id and gallery_image.facility_area.cover_image:
        return gallery_image.facility_area.cover_image.url
    return None


def facilities(request):
    category = request.GET.get('cat')
    facility_areas = FacilityArea.objects.filter(is_active=True).order_by('display_order')
    gallery_qs = GalleryImage.objects.filter(is_active=True).select_related('facility_area')

    if category:
        gallery_qs = gallery_qs.filter(category_tag=category)

    gallery_qs = gallery_qs.order_by('display_order', 'id')
    categories = GalleryImage.CATEGORY_CHOICES

    gallery_items = []
    linked_area_ids = set()

    for img in gallery_qs:
        image_url = _resolve_gallery_image_url(img)
        gallery_items.append({
            'title': img.title,
            'description': img.description,
            'category_label': img.get_category_tag_display(),
            'image_url': image_url,
            'sort_order': img.display_order,
        })
        if img.facility_area_id:
            linked_area_ids.add(img.facility_area_id)

    if not category:
        for area in facility_areas:
            if area.cover_image and area.id not in linked_area_ids:
                gallery_items.append({
                    'title': area.name,
                    'description': area.description,
                    'category_label': 'Infrastructure & Admin',
                    'image_url': area.cover_image.url,
                    'sort_order': area.display_order + 1000,
                })

    gallery_items.sort(key=lambda item: item['sort_order'])

    context = {
        'facility_areas': facility_areas,
        'gallery_items': gallery_items,
        'categories': categories,
        'selected_category': category,
        'active_page': 'facilities',
    }
    return render(request, 'facilities/facilities.html', context)
