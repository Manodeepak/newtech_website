from django.db import models

class Customer(models.Model):
    INDUSTRY_CHOICES = [
        ('OEM', 'Original Equipment Manufacturer (OEM)'),
        ('TIER1', 'Tier-1 Automotive Supplier'),
        ('HYDRAULIC', 'Construction & Hydraulic Equipment'),
        ('AUTOMOTIVE', 'Automotive Components'),
        ('INDUSTRIAL', 'Industrial Engineering'),
    ]

    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='customers/logos/', blank=True, null=True)
    industry_type = models.CharField(max_length=50, choices=INDUSTRY_CHOICES, default='OEM')
    description = models.TextField(blank=True, help_text="Component supply scope or domain")
    key_platforms = models.CharField(max_length=255, blank=True, help_text="e.g. 'Creta, Venue, Thar, Seltos, Volvo'")
    business_share = models.CharField(max_length=100, blank=True, help_text="e.g. '29% (Automobile)' or '30% (Hydraulic)'")
    website = models.URLField(blank=True)
    approved_for_public_display = models.BooleanField(default=True, help_text="Toggle public visibility on website")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Approved Customer"
        verbose_name_plural = "Approved Customers"
        ordering = ['display_order', 'name']

    def __str__(self):
        return f"{self.name} ({self.get_industry_type_display()})"
