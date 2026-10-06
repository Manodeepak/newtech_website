from django.db import models

class ProductCategory(models.Model):
    name = models.CharField(max_length=150, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    icon_name = models.CharField(max_length=50, default="cog", help_text="Icon identifier e.g., brake, hydraulic, cog, disc")
    image = models.ImageField(upload_to='products/categories/', blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Product Category"
        verbose_name_plural = "Product Categories"
        ordering = ['display_order', 'name']

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.CharField(max_length=300, help_text="Brief card overview")
    detailed_description = models.TextField()
    applications = models.TextField(help_text="Automotive models, Hydraulic machinery, Heavy machinery, Braking assemblies")
    specifications = models.TextField(blank=True, help_text="Technical specifications, dimensions, tolerances, materials")
    monthly_volume = models.CharField(max_length=100, blank=True, help_text="e.g. '95,500 Nos/Month' or '106,000 Nos/Month'")
    oem_platforms = models.CharField(max_length=255, blank=True, help_text="e.g. 'Hyundai Creta, Venue, Kia Seltos, Tata Altroz'")
    tier1_customer = models.CharField(max_length=200, blank=True, help_text="e.g. 'ILJIN, Myunghwa, Brakes India, Woosu, Wipro'")
    primary_image = models.ImageField(upload_to='products/catalog/', blank=True, null=True)
    is_featured = models.BooleanField(default=False, help_text="Show on Home page featured section")
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"
        ordering = ['display_order', 'name']

    def __str__(self):
        return f"{self.name} ({self.category.name})"


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='additional_images')
    image = models.ImageField(upload_to='products/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Product Image"
        verbose_name_plural = "Product Images"
        ordering = ['display_order', 'id']

    def __str__(self):
        return f"Gallery image for {self.product.name}"
