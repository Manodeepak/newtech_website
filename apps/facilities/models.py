from django.db import models

class FacilityArea(models.Model):
    name = models.CharField(max_length=150, help_text="e.g. Shop Floor, Administration Block, Metrology Laboratory, Final Inspection")
    slug = models.SlugField(unique=True)
    description = models.TextField()
    cover_image = models.ImageField(upload_to='facilities/covers/', blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Facility Area"
        verbose_name_plural = "Facility Areas"
        ordering = ['display_order', 'name']

    def __str__(self):
        return self.name


class GalleryImage(models.Model):
    CATEGORY_CHOICES = [
        ('SHOP_FLOOR', 'Shop Floor & Production'),
        ('MACHINERY', 'High Precision Machinery'),
        ('METROLOGY', 'Metrology & QA Lab'),
        ('INFRASTRUCTURE', 'Infrastructure & Admin'),
        ('INSPECTION', 'Final Inspection & Display'),
    ]

    facility_area = models.ForeignKey(FacilityArea, on_delete=models.SET_NULL, null=True, blank=True, related_name='gallery_images')
    title = models.CharField(max_length=200)
    category_tag = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='SHOP_FLOOR')
    image = models.ImageField(upload_to='facilities/gallery/')
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Gallery Image"
        verbose_name_plural = "Gallery Images"
        ordering = ['display_order', 'id']

    def __str__(self):
        return self.title
