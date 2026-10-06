# NEWTECH AUTOCOMPONENTS PVT LTD — Official Web Platform & Custom CMS

**IATF 16949:2016 Certified Premier Automotive & Hydraulic Component Manufacturer**  
*Website Codebase & Management Documentation*

---

## 🚀 Quick Start (One-Click Launch)

To start the website on Windows:

1. **Double-click** `run_server.bat` located in the root folder (`E:\deepak\newtech_website\run_server.bat`).
2. The script will automatically:
   - Check the Python 3.14 virtual environment.
   - Run any pending database migrations.
   - Launch the Django development server on port `8000`.
   - Open your web browser directly to `http://127.0.0.1:8000/`.

### Manual Startup via PowerShell or Command Prompt:

```powershell
# Navigate to project directory
cd E:\deepak\newtech_website

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Verify migrations
python manage.py migrate

# Start the server
python manage.py runserver 0.0.0.0:8000
```

---

## 🌐 Key URL Endpoints

| Portal / Page | URL Path | Description |
| :--- | :--- | :--- |
| **Home Page** | `/` | Hero video banner, live statistics counter, vehicle platforms, product highlights |
| **About & Milestones** | `/about/` | Corporate history, 1,060+ team breakdown, sales revenue graph, milestones |
| **Group Companies** | `/group-companies/` | New AutoTech Industries, New Tech Hydraulic, New Tech Auto Brakes |
| **Product Catalog** | `/products/` | 6 divisions, keyword search (Creta, Thar, etc.), specs, and volume capacity |
| **Product Detail** | `/products/<slug>/` | High-res component views, technical parameters, vehicle platforms & RFQ |
| **10 Plants & Fleet** | `/manufacturing/` | 10 plants summary, 244-machine fleet matrix, 613K/month volume breakdown |
| **Quality & Metrology** | `/quality/` | TÜV NORD IATF certifications, ZEISS 3D CMM metrology systems, policy |
| **OEM Customers** | `/customers/` | Vehicle platform matrix (Hyundai, Tata, Kia, Mahindra, Volvo) & revenue ratio |
| **Plant Facilities** | `/facilities/` | Virtual plant tour, interactive full-screen photo zoom modal |
| **Careers** | `/careers/` | Active openings, department filtering, online resume application form |
| **Contact & RFQ** | `/contact/` | Contact headquarters, plant directory, RFQ form with pre-filled inquiries |
| **Custom CMS Portal** | `/cms/` | Streamlined administration portal for staff and management |
| **Django Admin** | `/admin/` | Standard Django ORM administration |

---

## 🔐 Administrative & CMS Access

- **Custom CMS URL:** `http://127.0.0.1:8000/cms/`
- **Django Admin URL:** `http://127.0.0.1:8000/admin/`

Existing staff user accounts:
- `admin`
- `mano`

*(To reset or create a new superuser password, execute `python manage.py createsuperuser`)*

---

## 🛠️ Diagnostics & Rectifications Performed

During full system audit, the following issues were identified and rectified:

1. **Virtual Environment Interpreter Path Rectified:**
   - `venv/pyvenv.cfg` contained invalid hardcoded paths referencing a different user (`IT Room`) and Drive `D:`.
   - Updated to current Python 3.14 runtime under `C:\Users\IT\...` and Drive `E:`.

2. **Database Migrations Applied:**
   - Applied 5 unapplied migrations for `company`, `customers`, `manufacturing`, `products`, and `quality` to ensure newly added model fields (staff metrics, business shares, special machine flags, monthly volumes) are synchronized with SQLite.
   - Preserved SQLite database backup (`db.sqlite3.bak`).

3. **Favicon 404 Error Fixed:**
   - `templates/base.html` referenced `media/newtech_logo.png` which did not exist on disk, generating 404 errors on every page view. Updated to point to `media/logo.png`.

4. **Contact Form Validation & Data Retention Rectified:**
   - In `apps/enquiries/views.py`, failed validations wiped out form inputs and failed to pass the 10-plant operating list to the template. Updated to retain user input (`form_data`) and maintain plant list visibility upon validation feedback.

5. **Product Multi-Field Search & Safe Category Filtering:**
   - Upgraded `apps/products/views.py` with multi-field `Q` search across component names, descriptions, vehicle platforms, and Tier-1 customers.
   - Replaced rigid 404 behavior with graceful category handling and added an integrated search bar in `product_list.html`.

6. **Interactive Photo Lightbox Connected:**
   - Connected `templates/facilities/facilities.html` and `product_detail.html` with `.lightbox-trigger` data attributes to activate the fullscreen modal viewer script in `main.js`.

7. **Brand Logo Proportions & Aspect Ratio:**
   - Replaced `height: 150%` and `object-fit: fill` in `static/css/main.css` with `object-fit: contain` and clean height limits to prevent logo distortion.

8. **Careers Department Filter Added:**
   - Added department filter buttons in `templates/careers/careers.html` so candidates can easily browse by engineering and manufacturing divisions.

9. **Quick RFQ Floating Action Button:**
   - Added a high-conversion floating RFQ button on all public pages for fast procurement quotes.

10. **One-Click Windows Launcher:**
    - Created `run_server.bat` for seamless double-click startup without typing command-line instructions.

---

## 📁 Project Structure

```text
E:\deepak\newtech_website\
│
├── apps/
│   ├── careers/          # Job postings, career applications, resume uploads
│   ├── company/          # Company profile, history, milestones, statistics
│   ├── core/             # Homepage, global context processor, website settings
│   ├── custom_admin/     # Custom dark-theme CMS dashboard for inquiries and jobs
│   ├── customers/        # Customer directory, OEM vehicle platform matrix
│   ├── enquiries/        # Contact inquiries and RFQ pipeline
│   ├── facilities/       # Plant facilities and interactive photo gallery
│   ├── manufacturing/    # 10 plants, 244-machine fleet, production volume matrix
│   ├── products/         # 6-division product catalog and technical specifications
│   └── quality/          # IATF certifications, ZEISS metrology, quality policy
│
├── config/               # Django project settings, WSGI, and URL routing
├── media/                # Uploaded resumes, plant cover photos, and gallery images
├── static/
│   ├── css/main.css      # Industrial automotive theme stylesheet
│   ├── js/main.js       # Accessible navigation drawer, lightbox, and counter animations
│   └── media/            # Brand logo, background video (home.mp4), images
├── templates/            # HTML5 responsive templates
├── venv/                 # Python 3.14 virtual environment
├── db.sqlite3            # Production SQLite database with existing seed data
├── manage.py             # Django management CLI
├── run_server.bat        # One-click Windows server launcher
└── README.md             # Project documentation
```

---
*Maintained by Newtech Autocomponents Engineering & Digital Systems Team.*
