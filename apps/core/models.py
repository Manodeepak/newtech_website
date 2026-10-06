from django.db import models

class WebsiteSetting(models.Model):
    key = models.CharField(max_length=100, unique=True, help_text="Unique setting identifier e.g., phone, email, address")
    value = models.TextField(help_text="Setting value")
    description = models.CharField(max_length=255, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Website Setting"
        verbose_name_plural = "Website Settings"
        ordering = ['key']

    def __str__(self):
        return f"{self.key}: {self.value[:30]}"
