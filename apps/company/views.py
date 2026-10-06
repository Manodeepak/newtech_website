from django.shortcuts import render
from company.models import CompanyProfile, CompanyStatistic, GroupCompany, Milestone

def about(request):
    profile = CompanyProfile.objects.filter(is_active=True).first()
    statistics = CompanyStatistic.objects.filter(is_active=True).order_by('display_order')
    milestones = Milestone.objects.filter(is_active=True).order_by('display_order', 'year')
    group_companies = GroupCompany.objects.filter(is_active=True).order_by('display_order')

    sales_trend = [
        {'year': '05-06', 'revenue': '2.11', 'bar_pct': 5},
        {'year': '06-07', 'revenue': '3.07', 'bar_pct': 7},
        {'year': '07-08', 'revenue': '3.92', 'bar_pct': 8},
        {'year': '08-09', 'revenue': '4.04', 'bar_pct': 9},
        {'year': '10-11', 'revenue': '5.34', 'bar_pct': 11},
        {'year': '11-12', 'revenue': '5.97', 'bar_pct': 12},
        {'year': '12-13', 'revenue': '16.47', 'bar_pct': 22},
        {'year': '13-14', 'revenue': '15.52', 'bar_pct': 21},
        {'year': '14-15', 'revenue': '18.26', 'bar_pct': 24},
        {'year': '15-16', 'revenue': '23.42', 'bar_pct': 29},
        {'year': '16-17', 'revenue': '35.60', 'bar_pct': 40},
        {'year': '17-18', 'revenue': '47.28', 'bar_pct': 50},
        {'year': '18-19', 'revenue': '51.25', 'bar_pct': 54},
        {'year': '19-20', 'revenue': '56.38', 'bar_pct': 59},
        {'year': '20-21', 'revenue': '59.47', 'bar_pct': 62},
        {'year': '21-22', 'revenue': '80.78', 'bar_pct': 78},
        {'year': '22-23', 'revenue': '104.70', 'bar_pct': 95},
        {'year': '23-24', 'revenue': '104.60', 'bar_pct': 95},
        {'year': '24-25', 'revenue': '111.34', 'bar_pct': 100},
    ]

    team_breakdown = [
        {'role': 'Machine Operators', 'count': '700', 'desc': 'Skilled CNC, VMC, HMC, and VTL machine operators maintaining continuous 3-shift production', 'icon': 'users'},
        {'role': 'Technical Staff', 'count': '220', 'desc': 'Quality control inspectors, CMM engineers, manufacturing specialists & tooling leads', 'icon': 'award'},
        {'role': 'Administration Staff', 'count': '130', 'desc': 'Logistics, supply chain, procurement, ERP coordination & plant HR management', 'icon': 'factory'},
        {'role': 'Design & Development', 'count': '10', 'desc': 'CAD/CAM engineering, tool design, fixture development & rapid prototyping', 'icon': 'cpu'},
    ]

    export_destinations = ['United States', 'Finland', 'Sweden', 'Poland', 'Romania', 'Brazil']

    context = {
        'profile': profile,
        'statistics': statistics,
        'milestones': milestones,
        'group_companies': group_companies,
        'sales_trend': sales_trend,
        'team_breakdown': team_breakdown,
        'export_destinations': export_destinations,
        'active_page': 'about',
    }
    return render(request, 'company/about.html', context)

def group_companies(request):
    groups = GroupCompany.objects.filter(is_active=True).order_by('display_order')
    return render(request, 'company/group_companies.html', {'groups': groups, 'active_page': 'about'})
