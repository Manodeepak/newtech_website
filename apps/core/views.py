from django.shortcuts import render
from company.models import CompanyProfile, CompanyStatistic, GroupCompany, Milestone
from products.models import ProductCategory, Product
from manufacturing.models import Plant, Machine
from quality.models import Certification, QualityEquipment
from customers.models import Customer
from facilities.models import FacilityArea, GalleryImage

def home(request):
    profile = CompanyProfile.objects.filter(is_active=True).first()
    statistics = CompanyStatistic.objects.filter(is_active=True).order_by('display_order')
    group_companies = GroupCompany.objects.filter(is_active=True).order_by('display_order')
    categories = ProductCategory.objects.filter(is_active=True).order_by('display_order')
    featured_products = Product.objects.filter(is_active=True, is_featured=True).select_related('category')[:6]
    if not featured_products:
        featured_products = Product.objects.filter(is_active=True).select_related('category')[:6]
    
    plants = Plant.objects.filter(is_active=True).order_by('display_order')[:3]
    quality_equip = QualityEquipment.objects.filter(is_active=True).order_by('display_order')[:4]
    approved_customers = Customer.objects.filter(is_active=True, approved_for_public_display=True).order_by('display_order')[:6]

    export_countries = ['United States', 'Finland', 'Sweden', 'Poland', 'Romania', 'Brazil']
    vehicle_platforms = [
        {'name': 'Hyundai Creta', 'type': 'SUV', 'volume': '29,000 /mo', 'customer': 'ILJIN'},
        {'name': 'Tata Punch & Punch EV', 'type': 'Compact SUV / EV', 'volume': '41,500 /mo', 'customer': 'Brakes India'},
        {'name': 'Kia Seltos & Sonet', 'type': 'Mid SUV / Compact', 'volume': '38,000 /mo', 'customer': 'Myunghwa'},
        {'name': 'Mahindra Thar (W502)', 'type': '4x4 Off-Roader', 'volume': '16,000 /mo', 'customer': 'Brakes India'},
        {'name': 'Tata Safari & Harrier', 'type': 'Premium SUV', 'volume': '9,000 /mo', 'customer': 'Brakes India'},
        {'name': 'Volvo Commercial Trucks', 'type': 'Heavy Duty Truck', 'volume': '6,000 /mo', 'customer': 'Woosu / Volvo'},
        {'name': 'Hyundai Venue & i20', 'type': 'Compact / Hatchback', 'volume': '37,000 /mo', 'customer': 'ILJIN'},
        {'name': 'Tata Nexon EV', 'type': 'Electric Vehicle', 'volume': '12,000 /mo', 'customer': 'Brakes India'},
    ]

    context = {
        'profile': profile,
        'statistics': statistics,
        'group_companies': group_companies,
        'categories': categories,
        'featured_products': featured_products,
        'plants': plants,
        'quality_equip': quality_equip,
        'approved_customers': approved_customers,
        'export_countries': export_countries,
        'vehicle_platforms': vehicle_platforms,
        'active_page': 'home',
    }
    return render(request, 'core/home.html', context)

def privacy_policy(request):
    return render(request, 'core/privacy_policy.html', {'active_page': 'privacy'})

def terms(request):
    return render(request, 'core/terms.html', {'active_page': 'terms'})
