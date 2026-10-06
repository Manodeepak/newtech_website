from django.db.models.signals import post_save
from django.dispatch import receiver

from facilities.models import FacilityArea, GalleryImage


@receiver(post_save, sender=FacilityArea)
def sync_facility_cover_to_gallery(sender, instance, **kwargs):
    """Keep gallery in sync when a cover image is uploaded on a facility area."""
    if not instance.cover_image:
        return

    gallery, created = GalleryImage.objects.get_or_create(
        facility_area=instance,
        defaults={
            'title': instance.name,
            'description': instance.description,
            'category_tag': 'INFRASTRUCTURE',
            'display_order': instance.display_order,
            'is_active': instance.is_active,
            'image': instance.cover_image,
        },
    )

    if not created:
        updates = []
        if not gallery.image:
            gallery.image = instance.cover_image
            updates.append('image')
        if not gallery.is_active and instance.is_active:
            gallery.is_active = True
            updates.append('is_active')
        if updates:
            gallery.save(update_fields=updates)
