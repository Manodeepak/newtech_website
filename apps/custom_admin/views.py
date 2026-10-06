from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from enquiries.models import ContactEnquiry
from careers.models import JobApplication, JobOpening
from products.models import Product, ProductCategory
from company.models import CompanyStatistic, GroupCompany
from manufacturing.models import Plant
from quality.models import Certification

def cms_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('custom_admin:dashboard')
        
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None and user.is_staff:
            login(request, user)
            messages.success(request, f'Welcome back to Newtech CMS Dashboard, {user.username}.')
            return redirect('custom_admin:dashboard')
        else:
            messages.error(request, 'Invalid administrative credentials or insufficient staff permissions.')
            
    return render(request, 'custom_admin/login.html')

@login_required(login_url='/cms/login/')
def cms_logout(request):
    logout(request)
    messages.info(request, 'You have been logged out of the CMS portal.')
    return redirect('custom_admin:login')

@login_required(login_url='/cms/login/')
def cms_dashboard(request):
    total_enquiries = ContactEnquiry.objects.count()
    new_enquiries = ContactEnquiry.objects.filter(status='NEW').count()
    total_applications = JobApplication.objects.count()
    pending_applications = JobApplication.objects.filter(status='PENDING').count()
    active_jobs = JobOpening.objects.filter(is_active=True).count()
    total_products = Product.objects.count()
    total_plants = Plant.objects.count()

    recent_enquiries = ContactEnquiry.objects.all().order_by('-created_at')[:5]
    recent_applications = JobApplication.objects.select_related('job_opening').order_by('-applied_at')[:5]

    context = {
        'total_enquiries': total_enquiries,
        'new_enquiries': new_enquiries,
        'total_applications': total_applications,
        'pending_applications': pending_applications,
        'active_jobs': active_jobs,
        'total_products': total_products,
        'total_plants': total_plants,
        'recent_enquiries': recent_enquiries,
        'recent_applications': recent_applications,
        'active_section': 'dashboard',
    }
    return render(request, 'custom_admin/dashboard.html', context)

@login_required(login_url='/cms/login/')
def cms_enquiries(request):
    status_filter = request.GET.get('status')
    search = request.GET.get('q', '').strip()
    enquiries = ContactEnquiry.objects.all()

    if status_filter:
        enquiries = enquiries.filter(status=status_filter)
    if search:
        enquiries = enquiries.filter(name__icontains=search) | enquiries.filter(subject__icontains=search) | enquiries.filter(email__icontains=search)

    context = {
        'enquiries': enquiries.order_by('-created_at'),
        'selected_status': status_filter,
        'search': search,
        'active_section': 'enquiries',
    }
    return render(request, 'custom_admin/enquiries.html', context)

@login_required(login_url='/cms/login/')
def cms_enquiry_status(request, pk):
    enquiry = get_object_or_404(ContactEnquiry, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        notes = request.POST.get('admin_notes', '')
        if new_status in dict(ContactEnquiry.STATUS_CHOICES):
            enquiry.status = new_status
            enquiry.admin_notes = notes
            enquiry.save()
            messages.success(request, f'Enquiry #{enquiry.id} updated to {enquiry.get_status_display()}.')
    return redirect('custom_admin:enquiries')

@login_required(login_url='/cms/login/')
def cms_applications(request):
    status_filter = request.GET.get('status')
    applications = JobApplication.objects.select_related('job_opening').all()

    if status_filter:
        applications = applications.filter(status=status_filter)

    context = {
        'applications': applications.order_by('-applied_at'),
        'selected_status': status_filter,
        'active_section': 'applications',
    }
    return render(request, 'custom_admin/applications.html', context)

@login_required(login_url='/cms/login/')
def cms_application_status(request, pk):
    application = get_object_or_404(JobApplication, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        notes = request.POST.get('admin_notes', '')
        if new_status in dict(JobApplication.STATUS_CHOICES):
            application.status = new_status
            application.admin_notes = notes
            application.save()
            messages.success(request, f'Application by {application.full_name} updated.')
    return redirect('custom_admin:applications')

@login_required(login_url='/cms/login/')
def cms_products(request):
    products = Product.objects.select_related('category').order_by('display_order', 'name')
    return render(request, 'custom_admin/products.html', {'products': products, 'active_section': 'products'})

@login_required(login_url='/cms/login/')
def cms_product_toggle(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.is_active = not product.is_active
    product.save()
    messages.success(request, f'Product "{product.name}" status updated.')
    return redirect('custom_admin:products')

@login_required(login_url='/cms/login/')
def cms_statistics(request):
    if request.method == 'POST':
        stat_id = request.POST.get('stat_id')
        val = request.POST.get('value')
        if stat_id and val:
            stat = get_object_or_404(CompanyStatistic, pk=stat_id)
            stat.value = val
            stat.suffix = request.POST.get('suffix', '')
            stat.save()
            messages.success(request, f'Statistic "{stat.title}" updated to {stat.value} {stat.suffix}.')
    
    stats = CompanyStatistic.objects.all().order_by('display_order')
    return render(request, 'custom_admin/statistics.html', {'statistics': stats, 'active_section': 'statistics'})
