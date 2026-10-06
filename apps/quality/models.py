from django.db import models

class QualityPolicy(models.Model):
    title = models.CharField(max_length=200, default="Quality Assurance Policy")
    summary = models.TextField(help_text="Primary quality commitment statement")
    detailed_points = models.TextField(help_text="Key quality objectives and procedures")
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Quality Policy"
        verbose_name_plural = "Quality Policies"

    def __str__(self):
        return self.title


class Certification(models.Model):
    name = models.CharField(max_length=200, help_text="e.g., IATF 16949:2016 Certification")
    certificate_number = models.CharField(max_length=100, blank=True)
    issuing_organization = models.CharField(max_length=150, blank=True, help_text="e.g. TÜV NORD / ISO")
    site_location = models.CharField(max_length=200, blank=True, help_text="e.g. Chennai Site (Plot 119 & 134) / Gujarat Site (Plot 5186)")
    issue_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    certificate_document = models.FileField(upload_to='quality/certificates/docs/', blank=True, null=True)
    certificate_image = models.ImageField(upload_to='quality/certificates/images/', blank=True, null=True)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Quality Certification"
        verbose_name_plural = "Quality Certifications"
        ordering = ['display_order', 'id']

    def __str__(self):
        return self.name


class QualityEquipment(models.Model):
    name = models.CharField(max_length=200, help_text="e.g., ZEISS Contura G2 CMM, Surface Finish Tester")
    brand = models.CharField(max_length=100, blank=True, help_text="e.g. ZEISS")
    specifications = models.TextField(blank=True, help_text="Measuring range, accuracy specifications")
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='quality/equipment/', blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Inspection & Testing Equipment"
        verbose_name_plural = "Inspection & Testing Equipment"
        ordering = ['display_order', 'id']

    def __str__(self):
        return self.name
