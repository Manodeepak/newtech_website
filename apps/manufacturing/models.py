from django.db import models

class Plant(models.Model):
    plant_number = models.CharField(max_length=50, help_text="e.g., Plant 1, Plant 10")
    name = models.CharField(max_length=200, help_text="Unit name or facility title")
    location = models.CharField(max_length=200, help_text="e.g. Thirumudivakkam, Chennai / Gujarat")
    plot_no = models.CharField(max_length=100, blank=True, help_text="e.g. Plot No. : 119")
    address = models.TextField()
    description = models.TextField(blank=True, help_text="Primary manufacturing scope of this plant")
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    image = models.ImageField(upload_to='manufacturing/plants/', blank=True, null=True)
    capabilities = models.TextField(help_text="Bullet list or comma separated capabilities of this plant")
    machine_fleet_summary = models.CharField(max_length=255, blank=True, help_text="e.g. CNC: 6, VTL: 16, VMC: 29 (55 Total)")
    status = models.CharField(max_length=50, default="Active Operational Unit")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Manufacturing Plant"
        verbose_name_plural = "Manufacturing Plants"
        ordering = ['display_order', 'id']

    def __str__(self):
        return f"{self.plant_number} - {self.name} ({self.location})"


class MachineCategory(models.Model):
    name = models.CharField(max_length=100, help_text="e.g. CNC, VTL, VMC, CGM, SPM, KBM, HMC")
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Machine Category"
        verbose_name_plural = "Machine Categories"
        ordering = ['display_order', 'name']

    def __str__(self):
        return self.name


class Machine(models.Model):
    category = models.ForeignKey(MachineCategory, on_delete=models.CASCADE, related_name='machines')
    name = models.CharField(max_length=200, help_text="Machine model / type description")
    technical_specs = models.TextField(blank=True, help_text="Spindle speed, axis precision, bed size, tolerance range")
    image = models.ImageField(upload_to='manufacturing/machinery/', blank=True, null=True)
    count_note = models.CharField(max_length=100, blank=True, help_text="CMS editable count note e.g. 'Multiple High-Precision Units'")
    is_special_machine = models.BooleanField(default=False, help_text="Highlight as special purpose automated machinery")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Machinery & Equipment"
        verbose_name_plural = "Machinery & Equipment"
        ordering = ['display_order', 'id']

    def __str__(self):
        return f"{self.category.name}: {self.name}"
