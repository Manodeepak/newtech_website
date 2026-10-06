from django.db import models

class CompanyProfile(models.Model):
    name = models.CharField(max_length=200, default="NEWTECH AUTOCOMPONENTS PVT LTD")
    tagline = models.CharField(max_length=255, default="Challenges with World Technologies")
    certification_label = models.CharField(max_length=200, default="IATF 16949:2016 Certified Company")
    short_intro = models.TextField(help_text="Brief corporate introduction for hero and home page")
    detailed_history = models.TextField(blank=True, help_text="Detailed overview of manufacturing focus and capabilities")
    vision = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    quality_policy_summary = models.TextField(blank=True)
    turnover_highlight = models.CharField(max_length=100, default="₹111.34 Crores (FY 2024-25)", blank=True)
    monthly_volume_highlight = models.CharField(max_length=100, default="613,000+ Nos/Month (~7.3M/Year)", blank=True)
    workforce_total = models.CharField(max_length=50, default="1,060+", blank=True)
    technical_staff = models.CharField(max_length=50, default="220", blank=True)
    design_development_staff = models.CharField(max_length=50, default="10", blank=True)
    admin_staff = models.CharField(max_length=50, default="130", blank=True)
    machine_operators = models.CharField(max_length=50, default="700", blank=True)
    export_destinations = models.CharField(max_length=255, default="United States, Finland, Sweden, Poland, Romania, Brazil", blank=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Company Profile"
        verbose_name_plural = "Company Profiles"

    def __str__(self):
        return self.name


class CompanyStatistic(models.Model):
    title = models.CharField(max_length=100, help_text="e.g. Manufacturing Plants, Team Strength, Machines Count")
    value = models.CharField(max_length=50, help_text="e.g. 10+, 1000+, 230+")
    suffix = models.CharField(max_length=30, blank=True, help_text="e.g. Units, SQ.FT, Tons/Yr")
    description = models.CharField(max_length=255, blank=True)
    icon_name = models.CharField(max_length=50, default="factory", help_text="SVG icon key: factory, users, cpu, award, check-circle, map-pin")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Company Statistic"
        verbose_name_plural = "Company Statistics"
        ordering = ['display_order', 'id']

    def __str__(self):
        return f"{self.title}: {self.value} {self.suffix}"


class GroupCompany(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    business_focus = models.CharField(max_length=255, help_text="e.g., Manufacturing of construction-equipment hydraulic parts")
    description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='company/group/', blank=True, null=True)
    website_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Group Company"
        verbose_name_plural = "Group Companies"
        ordering = ['display_order', 'name']

    def __str__(self):
        return self.name


class Milestone(models.Model):
    year = models.CharField(max_length=20, help_text="e.g. 2005, 2012, 2020")
    title = models.CharField(max_length=200)
    description = models.TextField()
    achievement = models.CharField(max_length=255, blank=True, help_text="Key milestone highlight")
    image = models.ImageField(upload_to='company/milestones/', blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Company Milestone"
        verbose_name_plural = "Company Milestones"
        ordering = ['display_order', 'year']

    def __str__(self):
        return f"{self.year} - {self.title}"
