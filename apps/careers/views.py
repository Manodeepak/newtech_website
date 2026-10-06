from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.conf import settings
from careers.models import JobOpening, JobApplication
import os

def careers(request):
    openings = JobOpening.objects.filter(is_active=True).order_by('-created_at')
    departments = openings.values_list('department', flat=True).distinct()

    dept_filter = request.GET.get('department')
    if dept_filter:
        openings = openings.filter(department=dept_filter)

    context = {
        'openings': openings,
        'departments': departments,
        'selected_department': dept_filter,
        'active_page': 'careers',
    }
    return render(request, 'careers/careers.html', context)

def job_detail(request, slug):
    job = get_object_or_404(JobOpening, slug=slug, is_active=True)
    return render(request, 'careers/job_detail.html', {'job': job, 'active_page': 'careers'})

def apply_job(request, job_id):
    job = get_object_or_404(JobOpening, id=job_id, is_active=True)
    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        qualification = request.POST.get('qualification', '').strip()
        experience_years = request.POST.get('experience_years', '').strip()
        cover_letter = request.POST.get('cover_letter', '').strip()
        consent_agreed = request.POST.get('consent_agreed') == 'on'
        resume_file = request.FILES.get('resume')

        if not (full_name and email and phone and resume_file and consent_agreed):
            messages.error(request, 'Please complete all required fields and accept consent terms.')
            return redirect('careers:job_detail', slug=job.slug)

        # File type and size validation
        ext = os.path.splitext(resume_file.name)[1].lower()
        if ext not in getattr(settings, 'ALLOWED_RESUME_EXTENSIONS', ['.pdf', '.doc', '.docx']):
            messages.error(request, 'Invalid resume format. Only PDF, DOC, and DOCX files are allowed.')
            return redirect('careers:job_detail', slug=job.slug)

        if resume_file.size > getattr(settings, 'MAX_UPLOAD_SIZE', 10 * 1024 * 1024):
            messages.error(request, 'File size exceeds 10MB limit.')
            return redirect('careers:job_detail', slug=job.slug)

        JobApplication.objects.create(
            job_opening=job,
            full_name=full_name,
            email=email,
            phone=phone,
            qualification=qualification,
            experience_years=experience_years,
            resume=resume_file,
            cover_letter=cover_letter,
            consent_agreed=consent_agreed,
        )
        messages.success(request, 'Your application has been successfully submitted! Our HR team will contact you shortly.')
        return redirect('careers:careers')

    return redirect('careers:job_detail', slug=job.slug)
