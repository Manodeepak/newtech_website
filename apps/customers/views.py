from django.shortcuts import render
from customers.models import Customer

def customers(request):
    industry_filter = request.GET.get('type')
    approved_customers = Customer.objects.filter(is_active=True, approved_for_public_display=True)

    if industry_filter:
        approved_customers = approved_customers.filter(industry_type=industry_filter)

    approved_customers = approved_customers.order_by('display_order', 'name')
    industry_choices = Customer.INDUSTRY_CHOICES

    oem_vehicle_matrix = [
        {'oem': 'Hyundai Motor India', 'tier1': 'ILJIN Automotive', 'model': 'Hyundai Creta (SP2i)', 'part': 'Steering Knuckle', 'volume': '29,000 /Month'},
        {'oem': 'Tata Motors', 'tier1': 'Brakes India', 'model': 'Tata Punch (X445 Gen 1)', 'part': 'Steering Knuckle', 'volume': '34,000 /Month'},
        {'oem': 'Hyundai Motor India', 'tier1': 'ILJIN Automotive', 'model': 'Hyundai Venue (QXi)', 'part': 'Steering Knuckle', 'volume': '24,000 /Month'},
        {'oem': 'Kia Motors', 'tier1': 'Myunghwa India', 'model': 'Kia Sonet (QY)', 'part': 'Steering Knuckle', 'volume': '21,000 /Month'},
        {'oem': 'Tata Motors', 'tier1': 'Brakes India / ILJIN', 'model': 'Tata Altroz (TATAX451)', 'part': 'Knuckle & Diffcase (CF2)', 'volume': '32,000 /Month'},
        {'oem': 'Hyundai Motor India', 'tier1': 'ILJIN / Woosu', 'model': 'Hyundai i10 / Aura (BA)', 'part': 'Knuckle & Diffcase (CF1)', 'volume': '40,000 /Month'},
        {'oem': 'Mahindra & Mahindra', 'tier1': 'Brakes India', 'model': 'Mahindra Thar (W502)', 'part': 'Steering Knuckle', 'volume': '16,000 /Month'},
        {'oem': 'Kia Motors', 'tier1': 'Myunghwa India', 'model': 'Kia Seltos (SU2i)', 'part': 'Knuckle & Diffcase (CF3)', 'volume': '20,000 /Month'},
        {'oem': 'Hyundai (Export)', 'tier1': 'Myunghwa India', 'model': 'Hyundai i20 Turkey (BC3)', 'part': 'Steering Knuckle', 'volume': '28,000 /Month'},
        {'oem': 'Tata Motors', 'tier1': 'Brakes India', 'model': 'Tata Nexon EV (MCE2)', 'part': 'Steering Knuckle', 'volume': '12,000 /Month'},
        {'oem': 'Tata Motors', 'tier1': 'Brakes India', 'model': 'Tata Safari / Harrier (Q5 Gen 3)', 'part': 'Knuckle & Caliper Bracket', 'volume': '9,000 /Month'},
        {'oem': 'Tata Motors', 'tier1': 'Brakes India', 'model': 'Tata Punch EV (X413 H)', 'part': 'Steering Knuckle', 'volume': '7,500 /Month'},
        {'oem': 'Hyundai Motor India', 'tier1': 'ILJIN Automotive', 'model': 'Hyundai Verna (BN7i)', 'part': 'Knuckle & Diffcase (CF2)', 'volume': '8,500 /Month'},
        {'oem': 'Hyundai Motor India', 'tier1': 'ILJIN Automotive', 'model': 'Hyundai Exter (AI3-SUV)', 'part': 'Steering Knuckle', 'volume': '13,000 /Month'},
        {'oem': 'Volvo Commercial Vehicles', 'tier1': 'Woosu India / Brakes India', 'model': 'Volvo Heavy Truck (FCA F)', 'part': 'Exhaust Manifold & Knuckles', 'volume': '6,000 /Month'},
    ]

    auto_ratios = [
        {'name': 'ILJIN Automotive', 'pct': '29%'},
        {'name': 'Brakes India (Chennai)', 'pct': '20%'},
        {'name': 'Myunghwa India', 'pct': '20%'},
        {'name': 'Brakes India (Gujarat)', 'pct': '11%'},
        {'name': 'Woosu India', 'pct': '10%'},
        {'name': 'Super Auto Forge (SAF)', 'pct': '5%'},
        {'name': 'JS Auto Cast', 'pct': '3%'},
        {'name': 'JM Frictech India', 'pct': '1%'},
        {'name': 'Sathya Auto', 'pct': '1%'},
    ]

    hydraulic_ratios = [
        {'name': 'Wipro - Domestic', 'pct': '30%'},
        {'name': 'Wipro - Export Division', 'pct': '29%'},
        {'name': 'Hydroline Smart Hydraulics', 'pct': '19%'},
        {'name': 'Precision Hydraulics Cylinders', 'pct': '15%'},
        {'name': 'TAFE Access', 'pct': '3%'},
        {'name': 'Proserv India', 'pct': '2%'},
        {'name': 'Sai Deepa', 'pct': '2%'},
    ]

    export_destinations = ['United States', 'Finland', 'Sweden', 'Poland', 'Romania', 'Brazil']

    context = {
        'customers': approved_customers,
        'industry_choices': industry_choices,
        'selected_industry': industry_filter,
        'oem_vehicle_matrix': oem_vehicle_matrix,
        'auto_ratios': auto_ratios,
        'hydraulic_ratios': hydraulic_ratios,
        'export_destinations': export_destinations,
        'active_page': 'customers',
    }
    return render(request, 'customers/customers.html', context)
