from django.shortcuts import render
from quality.models import QualityPolicy, Certification, QualityEquipment

def quality(request):
    policy = QualityPolicy.objects.filter(is_active=True).first()
    certifications = Certification.objects.filter(is_active=True).order_by('display_order')
    equipment = QualityEquipment.objects.filter(is_active=True).order_by('display_order')

    qa_pillars = [
        {'title': 'Zero-Defect Philosophy', 'desc': '100 PPM certified quality track record with leading automotive Tier-1 OEMs.', 'icon': 'award'},
        {'title': '3D CMM Volumetric Traceability', 'desc': 'Sub-micron coordinate inspection using ZEISS Contura G2, Spectrum & Vista scanning systems.', 'icon': 'cpu'},
        {'title': 'Micro-Finish Surface Metrology', 'desc': 'Strict Ra 0.4 roughness control on critical sealing faces via ZEISS Surfcom Flex & Contour Graph.', 'icon': 'sliders'},
        {'title': 'Dual-Site IATF 16949 Audits', 'desc': 'TÜV NORD certified manufacturing operations across Chennai and Gujarat sites.', 'icon': 'check-circle'},
    ]

    context = {
        'policy': policy,
        'certifications': certifications,
        'equipment': equipment,
        'qa_pillars': qa_pillars,
        'active_page': 'quality',
    }
    return render(request, 'quality/quality.html', context)
