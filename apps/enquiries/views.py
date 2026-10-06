from django.shortcuts import render, redirect
from django.contrib import messages
from enquiries.models import ContactEnquiry
from manufacturing.models import Plant

def contact(request):
    plants = Plant.objects.filter(is_active=True).order_by('display_order')
    form_data = {
        'name': '',
        'company_name': '',
        'email': '',
        'phone': '',
        'subject': request.GET.get('subject', ''),
        'message': '',
    }

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        company_name = request.POST.get('company_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()

        form_data = {
            'name': name,
            'company_name': company_name,
            'email': email,
            'phone': phone,
            'subject': subject,
            'message': message_text,
        }

        if not (name and email and phone and subject and message_text):
            messages.error(request, 'Please complete all required fields (Name, Email, Phone, Subject, and Message).')
            return render(request, 'enquiries/contact.html', {
                'plants': plants,
                'form_data': form_data,
                'active_page': 'contact',
            })

        ContactEnquiry.objects.create(
            name=name,
            company_name=company_name,
            email=email,
            phone=phone,
            subject=subject,
            message=message_text,
            status='NEW'
        )
        messages.success(request, 'Thank you for reaching out to Newtech Autocomponents. Your inquiry has been received and our engineering team will respond within 24 hours.')
        return redirect('enquiries:contact')

    return render(request, 'enquiries/contact.html', {
        'plants': plants,
        'form_data': form_data,
        'active_page': 'contact',
    })
