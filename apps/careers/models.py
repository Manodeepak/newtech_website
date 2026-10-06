from django.db import models
from django.core.validators import FileExtensionValidator

class JobOpening(models.Model):
    EMPLOYMENT_CHOICES = [
        ('FULL_TIME', 'Full Time'),
        ('CONTRACT', 'Contract / Project'),
        ('INTERNSHIP', 'Trainee / Internship'),
    ]

    title = models.CharField(max_length=200, help_text="e.g. CNC Machine Programmer, Quality Assurance Engineer")
    slug = models.SlugField(unique=True)
    department = models.CharField(max_length=100, help_text="e.g. Machining Production, Quality Control, Maintenance")
    location = models.CharField(max_length=150, default="Thirumudivakkam, Chennai")
    employment_type = models.CharField(max_length=50, choices=EMPLOYMENT_CHOICES, default='FULL_TIME')
    experience_required = models.CharField(max_length=100, help_text="e.g. 3 - 5 Years")
    qualification = models.CharField(max_length=150, help_text="e.g. B.E. Mechanical / Diploma in Tool Engineering")
    description = models.TextField()
    responsibilities = models.TextField(help_text="Detailed responsibilities list")
    required_skills = models.TextField(help_text="Key technical skills required")
    closing_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Job Opening"
        verbose_name_plural = "Job Openings"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} ({self.department})"


class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending Review'),
        ('REVIEWED', 'Reviewed'),
        ('SHORTLISTED', 'Shortlisted'),
        ('REJECTED', 'Archived / Rejected'),
    ]

    job_opening = models.ForeignKey(JobOpening, on_delete=models.CASCADE, related_name='applications')
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    qualification = models.CharField(max_length=150)
    experience_years = models.CharField(max_length=50)
    resume = models.FileField(
        upload_to='careers/resumes/%Y/%m/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx'])],
        help_text="Allowed formats: PDF, DOC, DOCX. Max size 10MB."
    )
    cover_letter = models.TextField(blank=True)
    consent_agreed = models.BooleanField(default=True, help_text="Applicant agreed to data processing terms")
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='PENDING')
    admin_notes = models.TextField(blank=True, help_text="Internal HR evaluation notes")

    class Meta:
        verbose_name = "Job Application"
        verbose_name_plural = "Job Applications"
        ordering = ['-applied_at']

    def __str__(self):
        return f"Application by {self.full_name} for {self.job_opening.title}"
