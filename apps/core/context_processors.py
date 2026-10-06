from core.models import WebsiteSetting
from company.models import CompanyProfile, GroupCompany

def global_site_settings(request):
    """
    Global context processor making common settings available across all public templates.
    """
    settings_dict = {}
    try:
        for setting in WebsiteSetting.objects.all():
            settings_dict[setting.key] = setting.value
    except Exception:
        pass

    profile = None
    try:
        profile = CompanyProfile.objects.filter(is_active=True).first()
    except Exception:
        pass

    group_companies = []
    try:
        group_companies = GroupCompany.objects.filter(is_active=True).order_by('display_order')
    except Exception:
        pass

    return {
        'site_settings': settings_dict,
        'company_profile': profile,
        'group_companies': group_companies,
        'company_name': 'NEWTECH AUTOCOMPONENTS PVT LTD',
        'company_tagline': profile.tagline if profile else 'Challenges with World Technologies',
        'company_certification': 'IATF 16949:2016 Certified Company',
    }
