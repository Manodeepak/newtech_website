from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from company.models import CompanyProfile, CompanyStatistic
from products.models import ProductCategory, Product
from enquiries.models import ContactEnquiry
from careers.models import JobOpening, JobApplication
from django.core.files.uploadedfile import SimpleUploadedFile

class NewtechPublicWebsiteTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.profile = CompanyProfile.objects.create(
            name="NEWTECH AUTOCOMPONENTS PVT LTD",
            tagline="Challenges with World Technologies",
            short_intro="Premier IATF 16949 Certified Manufacturer"
        )
        self.cat = ProductCategory.objects.create(name="Braking Parts", slug="braking-parts")
        self.product = Product.objects.create(
            category=self.cat,
            name="Brake Disc Assembly",
            slug="brake-disc-assembly",
            short_description="Precision machined brake disc.",
            detailed_description="Ductile iron grey iron machining.",
            applications="Heavy duty braking"
        )

    def test_home_page_status(self):
        response = self.client.get(reverse('core:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "NEWTECH AUTOCOMPONENTS")
        self.assertContains(response, "Challenges with World Technologies")

    def test_about_page_status(self):
        response = self.client.get(reverse('company:about'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About Newtech")

    def test_product_list_and_detail(self):
        response = self.client.get(reverse('products:product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Brake Disc Assembly")

        detail_resp = self.client.get(reverse('products:product_detail', kwargs={'slug': self.product.slug}))
        self.assertEqual(detail_resp.status_code, 200)
        self.assertContains(detail_resp, "Brake Disc Assembly")

    def test_contact_form_submission(self):
        form_data = {
            'name': 'Test OEM Representative',
            'company_name': 'Global Automotive Corp',
            'email': 'oem@testglobal.com',
            'phone': '+91 99999 88888',
            'subject': 'RFQ for Steering Knuckles',
            'message': 'We require 5000 units monthly machining capacity.'
        }
        response = self.client.post(reverse('enquiries:contact'), form_data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactEnquiry.objects.count(), 1)
        enquiry = ContactEnquiry.objects.first()
        self.assertEqual(enquiry.subject, 'RFQ for Steering Knuckles')

    def test_career_job_application_flow(self):
        job = JobOpening.objects.create(
            title="CNC Programmer",
            slug="cnc-programmer",
            department="Production",
            experience_required="3 Years",
            qualification="Diploma",
            description="CNC operating"
        )
        fake_resume = SimpleUploadedFile("resume.pdf", b"PDF file content dummy", content_type="application/pdf")
        app_data = {
            'full_name': 'Jane Engineer',
            'email': 'jane@example.com',
            'phone': '+91 98765 00000',
            'qualification': 'Diploma Mechanical',
            'experience_years': '4 Years',
            'consent_agreed': 'on',
            'resume': fake_resume,
        }
        response = self.client.post(reverse('careers:apply_job', kwargs={'job_id': job.id}), app_data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(JobApplication.objects.count(), 1)


class NewtechCMSTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user('cmsadmin', 'admin@newtech.com', 'adminpass123', is_staff=True)

    def test_cms_unauthenticated_access_redirect(self):
        response = self.client.get(reverse('custom_admin:dashboard'))
        self.assertEqual(response.status_code, 302)

    def test_cms_login_and_dashboard_access(self):
        login_resp = self.client.post(reverse('custom_admin:login'), {'username': 'cmsadmin', 'password': 'adminpass123'})
        self.assertEqual(login_resp.status_code, 302)
        
        dash_resp = self.client.get(reverse('custom_admin:dashboard'))
        self.assertEqual(dash_resp.status_code, 200)
        self.assertContains(dash_resp, "Corporate CMS Dashboard")
