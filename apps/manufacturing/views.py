from django.shortcuts import render
from manufacturing.models import Plant, MachineCategory, Machine

def manufacturing(request):
    plants = Plant.objects.filter(is_active=True).order_by('display_order')
    machine_categories = MachineCategory.objects.prefetch_related('machines').order_by('display_order')
    special_machines = Machine.objects.filter(is_active=True, is_special_machine=True).order_by('display_order')

    machine_matrix = [
        {'plant': 'Plant 1 & 2', 'cnc': '6', 'vtl': '16', 'vmc': '29', 'cgm': '2', 'spm': '2', 'kbm': '-', 'hmc': '-', 'total': '55'},
        {'plant': 'Plant 3', 'cnc': '14', 'vtl': '1', 'vmc': '11', 'cgm': '-', 'spm': '-', 'kbm': '-', 'hmc': '-', 'total': '26'},
        {'plant': 'Plant 4', 'cnc': '17', 'vtl': '4', 'vmc': '11', 'cgm': '-', 'spm': '-', 'kbm': '-', 'hmc': '-', 'total': '32'},
        {'plant': 'Plant 5', 'cnc': '-', 'vtl': '4', 'vmc': '12', 'cgm': '-', 'spm': '-', 'kbm': '-', 'hmc': '-', 'total': '16'},
        {'plant': 'Plant 7', 'cnc': '35', 'vtl': '-', 'vmc': '12', 'cgm': '-', 'spm': '-', 'kbm': '-', 'hmc': '-', 'total': '47'},
        {'plant': 'Plant 8', 'cnc': '-', 'vtl': '4', 'vmc': '20', 'cgm': '-', 'spm': '-', 'kbm': '-', 'hmc': '3', 'total': '27'},
        {'plant': 'Plant 9', 'cnc': '9', 'vtl': '-', 'vmc': '9', 'cgm': '2', 'spm': '2', 'kbm': '-', 'hmc': '2', 'total': '24'},
        {'plant': 'Plant 10 (Gujarat)', 'cnc': '-', 'vtl': '6', 'vmc': '11', 'cgm': '-', 'spm': '-', 'kbm': '-', 'hmc': '-', 'total': '17'},
    ]
    matrix_totals = {'cnc': '81', 'vtl': '35', 'vmc': '115', 'cgm': '4', 'spm': '4', 'kbm': '-', 'hmc': '5', 'total': '244'}

    production_volume_summary = [
        {'part': 'Knuckle', 'customer': 'ILJIN (95.5k), MYUNGHWA (97k), BRAKES INDIA (104.5k)', 'volume': '297,000'},
        {'part': 'Plunger – PRI / SEC / DT-SEC', 'customer': 'Super Auto Forge (SAF)', 'volume': '106,000'},
        {'part': 'Diffcase (Differential Case)', 'customer': 'ILJIN (43k), WOOSU (20k)', 'volume': '63,000'},
        {'part': 'Hydraulic Cylinder Parts (Domestic)', 'customer': 'DOMESTIC - WIPRO, HINE, PHC', 'volume': '31,000'},
        {'part': 'Hydraulic Cylinder Parts (Export)', 'customer': 'EXPORT - WIPRO, HYDROLINE', 'volume': '30,000'},
        {'part': 'Piston – Primary / Sec', 'customer': 'Super Auto Forge (SAF)', 'volume': '30,000'},
        {'part': 'Lever Shift', 'customer': 'Woosu India', 'volume': '30,000'},
        {'part': 'Front Hub', 'customer': 'ILJIN (Sathya Auto)', 'volume': '21,000'},
        {'part': 'Wet Braking Housing', 'customer': 'JM Frictech India', 'volume': '5,000'},
    ]

    context = {
        'plants': plants,
        'machine_categories': machine_categories,
        'special_machines': special_machines,
        'machine_matrix': machine_matrix,
        'matrix_totals': matrix_totals,
        'production_volume_summary': production_volume_summary,
        'active_page': 'manufacturing',
    }
    return render(request, 'manufacturing/manufacturing.html', context)

def plants(request):
    plants_list = Plant.objects.filter(is_active=True).order_by('display_order')
    return render(request, 'manufacturing/plants.html', {'plants': plants_list, 'active_page': 'manufacturing'})

def machinery(request):
    categories = MachineCategory.objects.prefetch_related('machines').order_by('display_order')
    return render(request, 'manufacturing/machinery.html', {'categories': categories, 'active_page': 'manufacturing'})
