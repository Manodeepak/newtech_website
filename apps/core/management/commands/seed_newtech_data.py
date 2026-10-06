from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import WebsiteSetting
from company.models import CompanyProfile, CompanyStatistic, GroupCompany, Milestone
from products.models import ProductCategory, Product
from manufacturing.models import Plant, MachineCategory, Machine
from quality.models import QualityPolicy, Certification, QualityEquipment
from customers.models import Customer
from facilities.models import FacilityArea, GalleryImage
from careers.models import JobOpening

class Command(BaseCommand):
    help = 'Seeds 100% authentic data from official PDF for Newtech Autocomponents Pvt Ltd'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting comprehensive data seeding for NEWTECH AUTOCOMPONENTS PVT LTD...'))

        # 1. Superuser Creation
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@newtechauto.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Superuser created: admin / admin123'))

        # 2. Website Settings
        settings_data = [
            ('company_address', 'SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044, Tamil Nadu, India'),
            ('gujarat_address', 'Plot No. 5186, GIDC Estate, Ankleshwar, Bharuch, Gujarat - 393 002, India'),
            ('company_phone', '+91 44 2478 0000 / +91 44 2478 1111'),
            ('company_email', 'info@newtechautocomponents.com'),
            ('sales_email', 'sales@newtechautocomponents.com'),
            ('working_hours', 'Plant Operations: 24/7 (3 Shifts) | Corporate: Mon - Sat 8:30 AM - 5:30 PM'),
            ('google_maps_url', 'https://maps.google.com/?q=SIDCO+Industrial+Estate+Thirumudivakkam+Chennai'),
            ('annual_turnover', '₹111.34 Crores (FY 2024-25)'),
            ('monthly_volume', '613,000 Components / Month (~7.35 Million / Year)'),
            ('total_workforce', '1,060+ (700 Operators, 220 Technical Staff, 130 Admin, 10 R&D)'),
            ('export_countries', 'United States, Finland, Sweden, Poland, Romania, Brazil'),
        ]
        for key, val in settings_data:
            WebsiteSetting.objects.update_or_create(key=key, defaults={'value': val})

        # 3. Company Profile
        CompanyProfile.objects.update_or_create(
            id=1,
            defaults={
                'name': 'NEWTECH AUTO COMPONENTS PVT LTD',
                'tagline': 'Challenges with World Technologies',
                'certification_label': 'IATF 16949:2016 Certified Company (TÜV NORD)',
                'short_intro': (
                    'NEWTECH AUTO COMPONENTS PVT LTD is an IATF 16949:2016 certified tier-1 precision engineering and manufacturing company. '
                    'Operating across 10 modern manufacturing plants in Chennai and Gujarat with a fleet of 244 high-precision machines, '
                    'Newtech produces over 613,000 critical automotive and hydraulic components monthly for leading global OEMs.'
                ),
                'detailed_history': (
                    'Established in 2000 with a pioneering focus on high-precision machining, Newtech Auto Components Pvt Ltd has grown '
                    'into a premier Tier-1 partner for world-leading automotive OEMs and heavy hydraulic equipment manufacturers. '
                    'With 10 specialized manufacturing plants (Plants 1–9 at SIDCO Industrial Estate, Thirumudivakkam, Chennai and Plant 10 at GIDC Ankleshwar, Gujarat), '
                    'a robust fleet of 244 CNC, VMC, HMC, VTL, and SPM machines, and high-end ZEISS 3D CMM metrology laboratories, '
                    'Newtech delivers zero-defect precision across Steering Knuckles, Differential Cases, Front Wheel Hubs, Wet Braking Systems, '
                    'Hydraulic Cylinder Components, and Exhaust Manifolds.'
                ),
                'vision': 'To be the globally preferred precision manufacturing partner for automotive and hydraulic industries through technological mastery, innovation, and zero-defect quality.',
                'mission': 'Deliver world-class machined components by continuously investing in cutting-edge multi-axis machining technology, automated robotic solutions, empowered engineering talent, and rigorous IATF quality systems.',
                'quality_policy_summary': 'We at Newtech Auto Components Pvt Ltd are committed to manufacturing products with global quality standards, ensuring zero defects, 100% on-time delivery, and continuous improvement in all operational processes.',
                'turnover_highlight': '₹111.34 Crores (FY 2024-25)',
                'monthly_volume_highlight': '613,000+ Nos/Month (~7.35 Million/Year)',
                'workforce_total': '1,060+',
                'technical_staff': '220',
                'design_development_staff': '10',
                'admin_staff': '130',
                'machine_operators': '700',
                'export_destinations': 'United States, Finland, Sweden, Poland, Romania, Brazil',
                'is_active': True,
            }
        )

        # 4. Company Statistics
        stats = [
            ('Manufacturing Plants', '10', 'Units', '9 Plants in Thirumudivakkam, Chennai + 1 Plant in Gujarat', 'factory', 1),
            ('Machinery Fleet', '244', 'Units', 'CNC (89), VMC (115), VTL (25), HMC (7), CGM (4), SPM (4)', 'cpu', 2),
            ('Monthly Volume', '613K+', 'Nos/Month', 'Over 7.35 Million precision parts manufactured annually', 'award', 3),
            ('Sales Turnover', '₹111.34', 'Cr (24-25)', 'Consistent multi-decade financial growth milestone', 'check-circle', 4),
            ('Team Strength', '1,060+', 'Members', '700 Operators, 220 Tech Staff, 130 Admin, 10 R&D', 'users', 5),
            ('Global Exports', '6', 'Countries', 'Direct export to USA, Finland, Sweden, Poland, Romania, Brazil', 'map-pin', 6),
        ]
        CompanyStatistic.objects.all().delete()
        for title, val, suf, desc, icon, order in stats:
            CompanyStatistic.objects.create(
                title=title, value=val, suffix=suf, description=desc,
                icon_name=icon, display_order=order, is_active=True
            )

        # 5. Group Companies
        group_companies = [
            ('New AutoTech Industries', 'new-autotech-industries', 'Manufacturing of Construction Equipment’s Hydraulic Parts (Pistons, Covers, Rod Eyes)', 1),
            ('New Tech Hydraulic Pvt Ltd', 'newtech-hydraulic', 'Manufacturing of Hydraulic Parts — Dedicated Direct Export Division (USA & Europe)', 2),
            ('New Tech Auto Brakes', 'newtech-auto-brakes', 'Manufacturing of Agricultural Tractors Wet Braking Parts & Housings', 3),
        ]
        for gname, gslug, gfocus, gorder in group_companies:
            GroupCompany.objects.update_or_create(
                slug=gslug,
                defaults={'name': gname, 'business_focus': gfocus, 'display_order': gorder, 'is_active': True}
            )

        # 6. Detailed Milestones (2000 to 2025)
        milestones = [
            ('2000-2005', 'Foundation & First CNC Machining', 'Introduced first CNC machine and upgraded work area to 2,000 sq.ft. Commenced SOP for Super Auto Forge parts (2003-2004) and SOP of sockets to Lemforder, USA via ELFORGE Ltd.', 'Lemforder USA Export & First CNC Setup', 1),
            ('2006-2007', 'Plant 1 Commissioning & ISO Certification', 'Achieved ISO Quality Certification. Commissioned Plant-1 production on OWN premises at SIDCO Thirumudivakkam. Commenced SOP of hydraulic parts to M/S Wipro Infrastructure Ltd.', 'Plant 1 on Own Premises', 2),
            ('2008-2009', 'Hyundai Supplier Entry & 100 PPM Award', 'Commenced SOP PA Diffcase to M/S ILJIN Automotive. Awarded 100 PPM Quality Certification for HMI (Hyundai Motor India). Commenced SOP TRW HD parts to Super Auto Forge.', '100 PPM Hyundai Quality Award', 3),
            ('2009-2010', 'TS 16949 Certification & Best Partner Award', 'Achieved TS 16949:2009 Certification. Commenced SOP PA Knuckle to ILJIN for Hyundai i10. Received "Best Partner Award for New Product Development" from M/S Wipro Infrastructure Ltd.', 'Best Partner Award - Wipro', 4),
            ('2010-2011', 'Plant 2 Setup for Knuckle Volume', 'Commenced SOP RBI Knuckle to ILJIN for Hyundai Verna. Commissioned Plant-2 for major knuckle production volume ramp-up.', 'Plant 2 Commissioned', 5),
            ('2011-2012', 'Plant 3 Setup for Wipro Hydraulics', 'Commissioned Plant-3 dedicated to expanding hydraulic component machining for M/S Wipro Infrastructure Ltd.', 'Plant 3 Commissioned', 6),
            ('2012-2013', 'Grand i10 & Diffcase MXI SOP', 'Commenced SOP Diffcase MXI to ILJIN Automotive and SOP BA Knuckle to ILJIN for Hyundai Grand i10.', 'Grand i10 Platform Launch', 7),
            ('2013-2014', 'Zeiss Metrology & i20 Platforms', 'Commissioned Zeiss Contour Graph measuring machine. Commenced SOP IB & IBX Knuckle to ILJIN for Hyundai i20 & i20 Active, and SOP CV Joint Outer Race to Super Auto Forge.', 'Zeiss Contour Graph Commissioned', 8),
            ('2014-2015', 'Plant 4 & Wet Braking Expansion', 'Commissioned Plant-4 for CV Joint parts. Commenced SOP GB Knuckle to Myunghwa India for export models, SOP Wet Braking Housing to JM Frictech India, and SOP Inner/Outer Rings to ILJIN.', 'Plant 4 Commissioned', 9),
            ('2015-2016', 'Plant 5 & Direct Export Hydraulics', 'Commissioned Plant-5 for export hydraulic parts to Wipro Infrastructure Ltd. Commenced SOP Socket Housing to M/S QH Talbros India Pvt Ltd.', 'Plant 5 Commissioned', 10),
            ('2016-2017', 'Zeiss Contura G2 CMM & Precision Cylinders', 'Started precision machining for M/S Precision Hydraulics Cylinders. Commissioned Zeiss Contura G2 Scanning Model 3D CMM in metrology laboratory.', 'Zeiss Contura G2 CMM Installed', 11),
            ('2017-2020', 'Plant 6 & Multi-Axis SPM Automation', 'Commissioned Plant-6 for wet braking parts to JM Frictech. Upgraded machine fleet with automatic Pallet Changers, Surfcom Flex inspection, and 8-Axis SPM.', 'Plant 6 & 8-Axis SPM', 12),
            ('2020-2024', 'Plants 7, 8, 9, 10 & Global OEM Programs', 'Commissioned Plant-7 for direct export hydraulic parts; Plant-8 for Hyundai exhaust manifolds (JKM) & Mahindra Thar W502 Knuckles (Brakes India); Plant-9 for Hyundai/KIA differential parts & Volvo Truck exhaust manifolds with 4 HMCs; Commissioned Plant-10 in Ankleshwar, Gujarat; Installed Zeiss Spectrum CMM.', 'Plants 7, 8, 9, 10 & ₹111.34 Cr Turnover', 13),
        ]
        Milestone.objects.all().delete()
        for myear, mtitle, mdesc, mach, morder in milestones:
            Milestone.objects.create(
                year=myear, title=mtitle, description=mdesc,
                achievement=mach, display_order=morder, is_active=True
            )

        # 7. Manufacturing Plants (10 Total Plants)
        plants_data = [
            ('Plant 1', 'Machining Unit 1', 'Thirumudivakkam, Chennai', 'Plot No. 119, SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044', 'Primary CNC Turning, VTL and VMC Machining Center for automotive braking and knuckle components.', 'Plot No. 119', 'CNC: 6, VTL: 16, VMC: 29, CGM: 2, SPM: 2 (55 Machines shared with Plant 2)', 'CNC Turning, VTL Heavy Turning, VMC Milling, Cylindrical Grinding', 1),
            ('Plant 2', 'Knuckle Volume Unit 2', 'Thirumudivakkam, Chennai', 'Plot No. 134, SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044', 'High-volume dedicated machining facility for automotive steering knuckles (Creta, Seltos, Venue, Thar).', 'Plot No. 134', 'Integrated operations with Plant 1 battery for Tier-1 automotive knuckle lines', 'Heavy Duty Knuckle Boring, Facing, Drilling & Reaming', 2),
            ('Plant 3', 'Hydraulic Machining Unit 3', 'Thirumudivakkam, Chennai', 'Plot No. 143, SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044', 'Dedicated hydraulic cylinder machining line for Wipro Infrastructure Ltd & domestic hydraulic OEMs.', 'Plot No. 143', 'CNC: 14, VTL: 1, VMC: 11 (Total 26 Machines)', 'Precision Boring, Threading, Facing, Deep Hole Machining', 3),
            ('Plant 4', 'CV Joint & Drivetrain Unit 4', 'Thirumudivakkam, Chennai', 'Plot No. 137, SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044', 'Specialized drivetrain manufacturing unit producing CV Joint outer races, inner rings, and axle components.', 'Plot No. 137', 'CNC: 17, VTL: 4, VMC: 11 (Total 32 Machines)', 'CV Joint Race Turning, Spherical Machining, Spline Profiling', 4),
            ('Plant 5', 'Export Hydraulic Facility 5', 'Thirumudivakkam, Chennai', 'Plot No. 16, SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044', 'Dedicated export division manufacturing hydraulic cylinder pistons, glands, and head end covers.', 'Plot No. 16', 'VTL: 4, VMC: 12 (Total 16 Machines)', 'High Precision Piston Turning, Grooving, Sealing Face Super-Finishing', 5),
            ('Plant 6', 'Wet Braking Division 6', 'Thirumudivakkam, Chennai', 'Plot No. 130, SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044', 'Agricultural tractor wet braking housing and reaction cover production unit equipped with pallet changers.', 'Plot No. 130', 'Dedicated VMC Battery with Automated Pallet Changers & 8-Axis SPM', 'Wet Brake Housing Boring, Multi-hole Drilling, Surface Milling', 6),
            ('Plant 7', 'Direct Export Cylinders Unit 7', 'Thirumudivakkam, Chennai', 'Plot No. 131, SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044', 'High-capacity direct export machining facility for European and North American hydraulic machinery clients.', 'Plot No. 131', 'CNC: 35, VMC: 12 (Total 47 Machines)', 'High Volume CNC Turning, Multi-Axis Milling, Hydraulic Port Machining', 7),
            ('Plant 8', 'Exhaust Manifold & Knuckle Unit 8', 'Thirumudivakkam, Chennai', 'Plot No. 69, SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044', 'Advanced production unit for Hyundai exhaust manifolds (JKM) and Mahindra Thar W502 Knuckles.', 'Plot No. 69', 'VTL: 4, VMC: 20, HMC: 3 (Total 27 Machines)', 'HMC 4-Axis Machining, Automated Laser Welding, Automated Washing Line', 8),
            ('Plant 9', 'Differential & Volvo HMC Unit 9', 'Thirumudivakkam, Chennai', 'Plot No. 72, SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044', 'High-tech facility housing 4 HMCs for Volvo projects, Hyundai/KIA differential parts, and automated lines.', 'Plot No. 72', 'CNC: 9, VMC: 9, CGM: 2, SPM: 2, HMC: 2 (Total 24 Machines)', 'Mazak HCN5000 HMC Machining, Differential Spherical Turning, Grinding', 9),
            ('Plant 10', 'Gujarat Manufacturing Plant 10', 'Ankleshwar, Gujarat', 'Plot No. 5186, GIDC Estate, Ankleshwar, Bharuch, Gujarat - 393 002', 'State-of-the-art manufacturing plant strategically located in Western India to support OEM automotive & industrial demand.', 'Plot No. 5186', 'VTL: 6, VMC: 11 (Total 17 Machines)', 'Automotive Knuckle Machining, Braking Parts, Regional OEM Support', 10),
        ]
        Plant.objects.all().delete()
        for pnum, pname, ploc, padd, pdesc, pplot, pfleet, pcaps, porder in plants_data:
            Plant.objects.create(
                plant_number=pnum, name=pname, location=ploc, address=padd,
                description=pdesc, plot_no=pplot, machine_fleet_summary=pfleet,
                capabilities=pcaps, status='Active Operational Unit',
                display_order=porder, is_active=True
            )

        # 8. Machinery Categories & Machine Strength Fleet (Total: 244 Machines)
        m_categories = [
            ('CNC', 'Computer Numerical Control Turning Centers (Total 89 Units)', 'High-speed multi-axis CNC turning lathes for precision shafts, plungers, hubs, and pistons.', 1),
            ('VMC', 'Vertical Machining Centers (Total 115 Units)', 'Heavy-duty 3-axis and 4-axis VMCs with rigid cast beds for knuckles, differential carriers, and brake housings.', 2),
            ('VTL', 'Vertical Turret Lathes (Total 25 Units)', 'Heavy vertical turning lathes for large-diameter differential cases, wheel hubs, and brake drums.', 3),
            ('HMC', 'Horizontal Machining Centers (Total 7 Units)', 'High-productivity multi-pallet HMCs including Mazak HCN5000 for heavy exhaust manifolds & Volvo projects.', 4),
            ('CGM', 'Cylindrical Grinding Machines (Total 4 Units)', 'High-precision OD/ID cylindrical grinders achieving sub-micron surface finish (Ra 0.4).', 5),
            ('SPM', 'Special Purpose Machines (Total 4 Units)', 'Custom-engineered 8-axis SPM systems and dedicated drilling/tapping stations for high-volume automotive parts.', 6),
        ]
        MachineCategory.objects.all().delete()
        Machine.objects.all().delete()

        for mcname, mcdesc, mctech, mcorder in m_categories:
            mc = MachineCategory.objects.create(name=mcname, description=mcdesc, display_order=mcorder)
            Machine.objects.create(
                category=mc,
                name=f"High-Precision {mcname} Machining Battery",
                technical_specs=mctech,
                count_note='Active Fleet in 10 Plants',
                is_special_machine=False,
                display_order=1,
                is_active=True
            )

        # Add Specialized Machines
        hmc_cat = MachineCategory.objects.get(name='HMC')
        spm_cat = MachineCategory.objects.get(name='SPM')
        Machine.objects.create(
            category=hmc_cat,
            name='Mazak HCN5000 Horizontal Machining Center',
            technical_specs='High-speed twin-pallet HMC with 12,000 RPM spindle, rapid traverse, and micron repeatability for Volvo and Hyundai exhaust manifolds.',
            count_note='Flagship HMC Unit in Plant 8 & 9',
            is_special_machine=True,
            display_order=2,
            is_active=True
        )
        Machine.objects.create(
            category=spm_cat,
            name='Automated Laser Welding Machine (Infiweld Dual Station)',
            technical_specs='Automated dual-station high-precision laser welding machine specifically engineered for exhaust manifold assemblies.',
            count_note='Special Automated Welding Station (Plant 8)',
            is_special_machine=True,
            display_order=2,
            is_active=True
        )
        Machine.objects.create(
            category=spm_cat,
            name='Automated Multi-Stage Industrial Washing Machine',
            technical_specs='Continuous ultrasonic and high-pressure automated component washing and degreasing system for zero-particle cleanliness.',
            count_note='Automated Cleaning Line (Plant 8 & 9)',
            is_special_machine=True,
            display_order=3,
            is_active=True
        )

        # 9. Metrology Spectrum & QA Equipment (9 Systems)
        QualityPolicy.objects.update_or_create(
            id=1,
            defaults={
                'title': 'IATF 16949:2016 Certified Quality Management Policy',
                'summary': 'Newtech Auto Components Pvt Ltd is committed to zero defects, 100% on-time delivery, and continuous process optimization across all 10 manufacturing plants in Chennai and Gujarat.',
                'detailed_points': (
                    '1. Full compliance with IATF 16949:2016 automotive quality management system audited by TÜV NORD.\n'
                    '2. 100% in-process and final metrology verification using ZEISS 3D Coordinate Measuring Machines.\n'
                    '3. Strict sub-micron surface roughness control (Ra 0.4) using ZEISS Surfcom Flex and Surface Finish Testers.\n'
                    '4. Comprehensive PPAP Level 3, ISIR, SPC, and MSA documentation for all automotive and export programs.\n'
                    '5. Rigorous raw material traceability with spectro-chemical and metallurgical testing verification.'
                ),
                'is_active': True
            }
        )

        certifications_list = [
            ('IATF 16949:2016 — Chennai Main Site', 'IATF Reg: 0564966 / Cert: 44 111 140704-004', 'TÜV NORD CERT GmbH', 'Plot No. 119 & 134, SIDCO Industrial Estate, Thirumudivakkam, Chennai - 600 044', 'Manufacture of machined components for automotive braking, knuckles, differential units, and hydraulic parts.', 1),
            ('IATF 16949:2016 — Gujarat Plant 10 Site', 'IATF Reg: 0564966 / Appendix', 'TÜV NORD CERT GmbH', 'Plot No. 5186, GIDC Estate, Ankleshwar, Bharuch - 393 002, Gujarat, India', 'Manufacture of precision machined components for Western India automotive and industrial OEM assembly lines.', 2),
            ('ISO 9001:2015 Quality Management System', 'ISO-9001-QUAL-NTAC', 'TÜV NORD Quality Assurance', 'All Operating Units (Chennai & Gujarat)', 'Certified international standard for manufacturing excellence, corporate governance, and quality management.', 3),
        ]
        Certification.objects.all().delete()
        for cname, cnum, cby, csite, cdesc, corder in certifications_list:
            Certification.objects.create(
                name=cname, certificate_number=cnum, issuing_organization=cby,
                site_location=csite, description=cdesc, display_order=corder, is_active=True
            )

        equipment_list = [
            ('ZEISS Contura G2 CMM', 'ZEISS', 'Scanning model 3D Coordinate Measuring Machine delivering sub-micron volumetric precision for complex automotive knuckle and diffcase geometries.', 'Measuring Range: 1000 x 1200 x 600 mm | VAST Scanning Sensor'),
            ('ZEISS Spectrum CMM', 'ZEISS', 'High-accuracy CNC bridge-type 3D coordinate measuring system for high-volume component audit and PPAP inspection.', 'High Speed 3D Tactile Scanning | Temperature Compensation'),
            ('ZEISS Vista CMM', 'ZEISS', 'Fast optical and tactile CNC coordinate measuring station for immediate shopfloor quality verification.', 'High-throughput inspection for precision turned parts'),
            ('Electronica CMM', 'Electronica', 'Precision bridge CMM measuring station supporting production line quality inspection and dimensional verification.', 'Precision granite table with multi-probe stylus system'),
            ('ZEISS Contour Graph', 'ZEISS', 'High-resolution surface contour and profile measurement instrument for critical sealing radii and chamfers.', 'Sub-micron profile and radius tracking'),
            ('ZEISS Surface Finish Tester - 50A / Surfcom Flex', 'ZEISS / Accretech', 'High-precision surface roughness tester for critical hydraulic sealing faces, bore finishes, and piston rods.', 'Measures Ra, Rz, Rq, Rmax with high stylus resolution'),
            ('Mitutoyo 2D Height Master', 'Mitutoyo', 'Digital precision 2D height gauge with motorized probe for multi-feature planar height and hole center verification.', 'Resolution: 0.0001mm with statistical output'),
            ('Portable Surface Roughness Tester', 'Mitutoyo / ZEISS', 'Shop-floor digital surface roughness gauges for rapid in-process Ra measurement directly at machining cells.', 'Direct Ra / Rz digital readout with USB logging'),
            ('Video Measuring Machine (VMM)', 'Vista 2015', 'Non-contact high-resolution optical video measuring system for micro-geometry, edge profiles, and hole diameters.', 'High-resolution digital optical camera with 2D cross-hair software'),
        ]
        QualityEquipment.objects.all().delete()
        for eorder, (ename, ebrand, edesc, especs) in enumerate(equipment_list, 1):
            QualityEquipment.objects.create(
                name=ename, brand=ebrand, description=edesc,
                specifications=especs, display_order=eorder, is_active=True
            )

        # 10. Customer Categories & Approved OEM / Tier-1 Partners
        customers_data = [
            ('ILJIN Automotive Pvt Ltd', 'TIER1', 'Automotive Tier-1 supplier for Hyundai & Kia. Key components: Knuckle (95,500/mo), Diffcase (43,000/mo), Front Hub (21,000/mo).', 'Hyundai Creta, Venue, i20, Verna, Exter, Aura', '29% (Automobile)', 1),
            ('Myunghwa India Pvt Ltd', 'TIER1', 'Automotive Tier-1 supplier for Hyundai & Kia. Key components: Knuckle (97,000/mo) for domestic and global export platforms.', 'Hyundai i20 Turkey, Kia Sonet, Kia Seltos, Kia Carens', '20% (Automobile)', 2),
            ('Brakes India Limited', 'TIER1', 'Tier-1 braking & chassis systems partner for Tata Motors, Mahindra, and Volvo. Knuckle volume: 104,500/mo across Chennai and Gujarat plants.', 'Tata Safari/Harrier, Nexon EV, Punch, Altroz, Mahindra Thar, Volvo Truck', '31% (Automobile)', 3),
            ('Woosu India', 'TIER1', 'Tier-1 powertrain partner for Hyundai, Kia & Volvo. Key components: Lever Shift (30,000/mo), Diffcase (20,000/mo), Volvo Exhaust Manifolds.', 'Hyundai Creta, Verna, Venue, Kia Seltos, Volvo FCA F', '10% (Automobile)', 4),
            ('Super Auto Forge (SAF)', 'TIER1', 'Precision automotive forging & machining partner. Key components: Primary/Sec Pistons (30,000/mo), Plungers (106,000/mo), CV Joint Outer Races.', 'Passenger Vehicles & Light Commercial Vehicles', '5% (Automobile)', 5),
            ('Wipro Infrastructure Ltd (Wipro Hydraulics)', 'HYDRAULIC', 'Global hydraulic cylinder manufacturer. Key components: Hydraulic Cylinder Pistons, Head End Covers, Cap End Covers, Rod Eyes for domestic and export programs.', 'Caterpillar (CAT), JCB, Heavy Excavators & Loaders', '59% (Hydraulic)', 6),
            ('Hydroline (Smart Hydraulics)', 'HYDRAULIC', 'Leading international hydraulic actuator manufacturer. Key components: Export hydraulic cylinder heads, pistons, and manifold assemblies.', 'Heavy Mobile Hydraulics, Industrial Actuators (Export)', '19% (Hydraulic)', 7),
            ('Precision Hydraulics Cylinders', 'HYDRAULIC', 'High-reliability hydraulic cylinder manufacturer for material handling and construction machinery.', 'Forklifts, Telescopic Handlers, Earthmovers', '15% (Hydraulic)', 8),
            ('JM Frictech India (JMI)', 'TIER1', 'Specialized agricultural tractor wet braking system supplier. Key components: Wet Braking Housings (5,000/mo) and Reaction Plates.', 'Mahindra Tractors, TAFE, John Deere, Sonalika', '1% (Automobile)', 9),
            ('Hine Hydraulics', 'HYDRAULIC', 'Global wind power and industrial hydraulic systems manufacturer. Machined hydraulic blocks, valve bodies, and manifolds.', 'Acciona Windpower, Wind Turbines, Industrial Machinery', '0.77% (Hydraulic)', 10),
            ('Volvo Commercial Vehicles', 'OEM', 'Heavy-duty commercial vehicle manufacturer. High-precision exhaust manifold components and machined chassis parts.', 'Volvo Heavy Duty Truck (FCA F)', 'Direct/Tier-1 Supply', 11),
            ('Tata Motors', 'OEM', 'Leading Indian automotive manufacturer. Steering knuckles, differential cases, and braking parts supplied via Brakes India & ILJIN.', 'Safari, Harrier, Nexon EV, Punch, Punch EV, Altroz', 'OEM Platform Reach', 12),
            ('Mahindra & Mahindra (M&M)', 'OEM', 'Premier SUV and utility vehicle manufacturer. W502 Steering knuckles supplied via Brakes India.', 'Mahindra Thar (W502), Scorpio, XUV Series', 'OEM Platform Reach', 13),
            ('Hyundai Motor India (HMI) & Kia Motors', 'OEM', 'Global passenger vehicle OEMs. Precision steering knuckles, differential cases, wheel hubs, and shift levers.', 'Creta, Seltos, Venue, Sonet, i20, Verna, Carens, Exter', 'OEM Platform Reach', 14),
        ]
        Customer.objects.all().delete()
        for cname, ctype, cdesc, cplat, cshare, corder in customers_data:
            Customer.objects.create(
                name=cname, industry_type=ctype, description=cdesc,
                key_platforms=cplat, business_share=cshare,
                approved_for_public_display=True, display_order=corder, is_active=True
            )

        # 11. Product Categories & Products (Accurate to PDF)
        categories_data = [
            ('Steering Knuckles', 'knuckles', 'High-strength ductile iron and forged steering knuckles for passenger cars, SUVs, EVs, and commercial vehicles.', 'shield', 1),
            ('Differential Cases & Housings', 'differential-cases', 'Precision machined differential cases and carrier housings for automotive drivetrain platforms (PA, CF1, CF2, CF3 series).', 'settings', 2),
            ('Hydraulic Cylinder Components', 'hydraulic-components', 'Heavy-duty hydraulic cylinder pistons, plungers, head end covers, cap end covers, and forged rod eyes for earthmoving machinery.', 'droplet', 3),
            ('Wet Braking Systems', 'wet-braking-components', 'Oil-immersed tractor wet braking housings, reaction covers, actuator levers, and caliper supports.', 'sliders', 4),
            ('Automotive Chassis & Drivetrain', 'chassis-drivetrain', 'Front wheel hubs, shift levers, CV joint outer races, inner/outer rings, and precision bracket mountings.', 'cog', 5),
            ('Exhaust Manifolds & Special Assemblies', 'exhaust-manifolds', 'Laser-welded and precision HMC-machined exhaust manifold assemblies for commercial vehicle diesel engines.', 'tool', 6),
        ]
        ProductCategory.objects.all().delete()
        Product.objects.all().delete()

        products_data = {
            'knuckles': [
                ('Hyundai & Kia Platform Steering Knuckle', 'hyundai-kia-knuckle', 'Precision CNC and VMC machined ductile iron steering knuckles for Hyundai and Kia passenger vehicles.', 'Hyundai Creta (SP2i: 29k/mo), Venue (QXi: 24k/mo), i20 (Bi3: 13k/mo), Verna (BN7i: 8.5k/mo), Exter (AI3: 13k/mo), Aura/i10 (BA: 20k/mo), Kia Sonet (QY: 21k/mo), Kia Seltos (SU2i: 17k/mo), Carens (KY: 7k/mo), i20 Turkey Export (BC3: 28k/mo)', 'Material: High Grade Ductile Iron (SG Iron); Tolerance: ±0.005mm; Volume: 192,500 Nos/Month (ILJIN & Myunghwa); Testing: 100% ZEISS 3D CMM inspection', '192,500 Nos/Month', 'Creta, Venue, Seltos, Sonet, i20, Verna, Exter, Carens', 'ILJIN Automotive / Myunghwa India'),
                ('Tata Motors & Mahindra Steering Knuckle', 'tata-mahindra-knuckle', 'Heavy-duty steering knuckles for Tata SUV/EV platforms and Mahindra Thar off-road vehicles.', 'Tata Safari/Harrier (Q5 Gen 3: 9k/mo), Nexon EV (MCE2: 12k/mo), Tata Punch (X445: 34k/mo), Punch EV (X413H: 7.5k/mo), Tata Altroz (32k/mo), Mahindra Thar (W502: 16k/mo)', 'Material: Ductile Iron / Forged Alloy Steel; Tolerance: ±0.008mm; Volume: 104,500 Nos/Month; In-process inspection: Surface finish Ra 0.8, hole pitch CMM audit', '104,500 Nos/Month', 'Tata Punch, Safari, Harrier, Nexon EV, Altroz, Mahindra Thar (W502)', 'Brakes India Limited'),
            ],
            'differential-cases': [
                ('Automotive Differential Case (PA & CF Series)', 'differential-case-pa-cf', 'Precision bored and turned spherical differential case housings for small and mid-size vehicle platforms.', 'Hyundai i10/Eon/Santro (PA: 1000-1200cc, 43k/mo), i10/Aura (CF1: 1200-1400cc, 20k/mo), i20/Creta/Verna/Venue/Altroz (CF2: 1400cc Petrol, 2k/mo), Creta/Seltos (CF3: 1400cc Diesel, 3k/mo)', 'Material: Ductile Iron 600/3; Spherical Seat Precision: ±0.005mm; Volume: 63,000 Nos/Month; Balanced rotation and zero-leakage oil passageways', '63,000 Nos/Month', 'Hyundai i10, i20, Creta, Verna, Venue, Kia Seltos, Sonet, Tata Altroz', 'ILJIN Automotive / Woosu India'),
            ],
            'hydraulic-components': [
                ('Hydraulic Cylinder Piston & Plunger', 'hydraulic-piston-plunger', 'High-precision CNC turned and ground hydraulic cylinder pistons and plungers for heavy mobile construction machinery.', 'Caterpillar (CAT), JCB, Heavy Hydraulic Excavators, Backhoes, Wheel Loaders, Telescopic Handlers', 'Material: Forged Carbon/Alloy Steel; Surface Finish: Ra 0.4 Super-Finished; Volume: 136,000 Nos/Month (SAF & Wipro); Sealing groove concentricity < 0.005mm', '136,000 Nos/Month', 'Construction Excavators, Loaders, Material Handling Rams', 'Super Auto Forge / Wipro Infrastructure'),
                ('Head End Cover & Cap End Cover', 'head-end-cap-end-cover', 'Heavy hydraulic actuator end covers machined with precision threaded ports and seal pockets for high-pressure hydraulic cylinders.', 'Wipro Hydraulics, Hydroline Smart Hydraulics, Precision Hydraulics Cylinders (Domestic & Export)', 'Material: Cast Steel / Ductile Iron; Hydraulic Pressure Rating: Up to 450 Bar; Volume: 61,000 Nos/Month (31k Domestic + 30k Export); Thread Tolerance: 6H/6g', '61,000 Nos/Month', 'Hydraulic Rams for Mining, Earthmoving, Industrial Presses', 'Wipro Hydraulics / Hydroline / PHC'),
                ('Forged Hydraulic Rod Eye & Flange Mounts', 'hydraulic-rod-eye-flange', 'High-strength forged steel rod eyes and ported mounting heads machined to exact pin clearance tolerances.', 'Heavy Duty Hydraulic Actuators, Wind Turbine Pitch Actuators (Acciona / Hine Hydraulics)', 'Material: Forged Steel 42CrMo4; Pin Bore Tolerance: H7 (+0.015/-0.000mm); Ultrasonic crack tested; Phosphated / Zinc Plated finish', '30,000 Nos/Month', 'Windpower Actuators, Mining Excavators, Construction Rams', 'Wipro / Hydroline / Hine Hydraulics'),
            ],
            'wet-braking-components': [
                ('Agricultural Tractor Wet Braking Housing', 'tractor-wet-braking-housing', 'Oil-immersed wet braking system housings engineered for high heat dissipation and heavy torque absorption in agricultural tractors.', 'Mahindra Tractors, TAFE, Sonalika, Farm Equipment Off-Highway Vehicles', 'Material: Heavy Cast Iron; Machine: Dedicated VMC with Pallet Changers & 8-Axis SPM; Volume: 5,000 Nos/Month; Pressure tested for zero oil leakage', '5,000 Nos/Month', 'Agricultural Tractors & Off-Highway Heavy Equipment', 'JM Frictech India (JMI)'),
                ('Wet Brake Reaction Plate & Actuator Lever', 'wet-brake-reaction-plate-lever', 'Precision flat ground wet brake reaction plates, friction disc carriers, and machined brake actuation levers.', 'Tractor Wet Braking Assemblies, Brake Calipers, Differential Locks', 'Material: Alloy Steel Sheet / Forged Steel; Parallelism: < 0.02mm; Heat Treated & Anti-Corrosion Coated', '15,000 Nos/Month', 'Farm Tractors, Harvesters, Construction Vehicles', 'JM Frictech / Brakes India'),
            ],
            'chassis-drivetrain': [
                ('Front Wheel Hub Assembly', 'front-wheel-hub', 'Precision CNC and VTL turned front wheel hubs with integrated bearing seat and wheel bolt pitch circles.', 'Hyundai passenger car platforms, Kia compact SUVs, Commercial Axles', 'Material: Micro-Alloyed Steel / Ductile Iron; Runout: < 0.008mm; Volume: 21,000 Nos/Month; 100% CMM inspected for PCD and bearing race runout', '21,000 Nos/Month', 'Hyundai i10, i20, Aura, Kia Sonet, Commercial Axles', 'ILJIN (Sathya Auto)'),
                ('Precision Gear Shift Lever', 'gear-shift-lever', 'Automotive manual and automatic transmission gear selector shift levers machined to tight pivot tolerances.', 'Hyundai & Kia manual/automatic transmission selector mechanisms', 'Material: Forged Steel; Volume: 30,000 Nos/Month; Hardness: Induction hardened pivot balls; Cadmium / Zinc-Nickel plating', '30,000 Nos/Month', 'Hyundai Creta, Venue, Verna, Kia Seltos, Sonet', 'Woosu India'),
                ('CV Joint Outer Race & Sockets', 'cv-joint-outer-race', 'Cold forged and precision turned constant velocity joint outer races, inner rings, and Lemforder steering socket housings.', 'Passenger Vehicle Front-Wheel-Drive CV Axles, Export Steering Sockets (Lemforder USA)', 'Material: 20CrMo / 8620 Alloy Steel; Spherical track tolerance: ±0.006mm; Volume: High-volume continuous supply via Super Auto Forge & ELFORGE', '50,000+ Nos/Month', 'Passenger Car Drivetrains, Lemforder Steering Systems', 'Super Auto Forge / Lemforder USA / Talbros'),
            ],
            'exhaust-manifolds': [
                ('Volvo Truck Heavy Exhaust Manifold Assembly', 'volvo-exhaust-manifold', 'Multi-cylinder diesel engine exhaust manifolds machined on Mazak HCN5000 4-axis HMCs for Volvo heavy commercial vehicles.', 'Volvo Heavy Duty Commercial Truck Engines (FCA F Series)', 'Material: High Si-Mo Ductile Iron / Austenitic Stainless Steel; Machined on Mazak HCN5000 HMC; Volume: 6,000 Nos/Month; Helium leak tested and washed', '6,000 Nos/Month', 'Volvo Heavy Commercial Trucks (FCA F)', 'Woosu India / Volvo'),
                ('Hyundai Automated Laser-Welded Exhaust Manifold', 'hyundai-laser-welded-manifold', 'Specialized automated laser-welded and CNC-machined automotive engine exhaust manifolds.', 'Hyundai passenger vehicle and export engine programs (via JKM)', 'Process: Infiweld Dual Station Automated Laser Welding + Multi-Stage Automated Ultrasonic Washing; Zero spatter and 100% weld bead audit', '12,000 Nos/Month', 'Hyundai Passenger Cars & Commercial Engines', 'JKM / Hyundai'),
            ]
        }

        for cat_name, cat_slug, cat_desc, icon, cat_order in categories_data:
            cat = ProductCategory.objects.create(
                name=cat_name, slug=cat_slug, description=cat_desc,
                icon_name=icon, display_order=cat_order, is_active=True
            )
            for porder, pinfo in enumerate(products_data.get(cat_slug, []), 1):
                pname, pslug, pshort, papps, pspecs, pvol, pplat, ptier = pinfo
                Product.objects.create(
                    category=cat,
                    name=pname,
                    slug=pslug,
                    short_description=pshort,
                    detailed_description=f"{pshort} Manufactured across Newtech’s dedicated plants in Chennai and Gujarat using high-rigidity CNC turning batteries, 4-axis VMC/HMC systems, automated laser welding, and 100% ZEISS 3D CMM quality inspection.",
                    applications=papps,
                    specifications=pspecs,
                    monthly_volume=pvol,
                    oem_platforms=pplat,
                    tier1_customer=ptier,
                    is_featured=True if porder == 1 else False,
                    is_active=True,
                    display_order=porder,
                )

        # 12. Facilities & Gallery
        facilities = [
            ('Shop Floor & CNC Production Lines', 'shop-floor', 'Modern clean-room machining bays housing 244 CNC, VMC, HMC, and VTL multi-axis production lines with safety gangways and 5S standards.', 'SHOP_FLOOR', 1),
            ('Metrology & Quality Assurance Laboratory', 'metrology-lab', 'Temperature and humidity controlled standards laboratory equipped with ZEISS 3D CMMs, Contour Graph, and Surfcom Flex testers.', 'METROLOGY', 2),
            ('Automated Laser Welding & Washing Cell', 'laser-welding-cell', 'Infiweld dual-station automated laser welding machine and multi-stage automated ultrasonic component washing system.', 'MACHINERY', 3),
            ('Final Inspection & Zero-Defect Display Area', 'final-inspection', 'Dedicated final audit stations, visual sample display boards, optical profile verification, and export packaging line.', 'INSPECTION', 4),
            ('Administration, R&D & Conference Block', 'admin-block', 'Corporate office, design and development CAD/CAM workstations, employee training hall, and customer conference rooms.', 'INFRASTRUCTURE', 5),
        ]
        FacilityArea.objects.all().delete()
        GalleryImage.objects.all().delete()

        for fname, fslug, fdesc, fcat, forder in facilities:
            fa = FacilityArea.objects.create(
                name=fname, slug=fslug, description=fdesc,
                display_order=forder, is_active=True
            )
            GalleryImage.objects.create(
                facility_area=fa,
                title=f"{fname} - Operational View",
                category_tag=fcat,
                description=f"Authentic facility operations at Newtech Auto Components Pvt Ltd ({fname}).",
                display_order=forder,
                is_active=True
            )

        # 13. Job Openings
        jobs = [
            ('CNC & VMC Machine Programmer / Setter', 'cnc-vmc-programmer-setter', 'Machining Production', '3 - 6 Years', 'Diploma / B.E. in Mechanical / NTTF', 'Program, set up, and optimize Fanuc/Siemens 3/4/5-axis CNC turning and VMC milling lines for automotive knuckles and diffcases. Offset correction and cycle time reduction experience required.'),
            ('Quality Assurance & Metrology Engineer (ZEISS CMM)', 'quality-assurance-zeiss-cmm', 'Quality Control & Metrology', '2 - 5 Years', 'B.E. Mechanical / Diploma Tool Engineering', 'Operate ZEISS Contura G2 and Spectrum 3D CMM machines with Calypso software. Prepare PPAP Level 3, ISIR, SPC charts, and conduct process quality audits according to IATF 16949 standards.'),
            ('HMC Machine Operator & Setter (Mazak)', 'hmc-operator-mazak', 'Machining Production', '2 - 5 Years', 'ITI Machinist / Diploma Mechanical', 'Operate twin-pallet Mazak HCN5000 Horizontal Machining Centers for heavy exhaust manifold machining. Perform tool wear compensation and component dimensional audits.'),
            ('Maintenance Engineer (Mechanical / Electrical)', 'plant-maintenance-engineer', 'Plant Engineering', '3 - 6 Years', 'Diploma / B.E. Electrical or Mechanical', 'Preventive and breakdown maintenance of hydraulic CNC machines, VMCs, HMCs, laser welding stations, and plant power distribution systems.'),
        ]
        JobOpening.objects.all().delete()
        for jtitle, jslug, jdept, jexp, jqual, jdesc in jobs:
            JobOpening.objects.create(
                slug=jslug, title=jtitle, department=jdept, experience_required=jexp,
                qualification=jqual, description=jdesc,
                responsibilities='Strict compliance with drawing tolerances, IATF 16949 procedures, safety regulations, and 5S manufacturing standards.',
                required_skills='Engineering drawing interpretation, precision metrology instruments, GD&T understanding, zero-defect commitment.',
                is_active=True
            )

        self.stdout.write(self.style.SUCCESS('Successfully seeded ALL authentic PDF data for NEWTECH AUTOCOMPONENTS PVT LTD!'))
