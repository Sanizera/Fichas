from . import forms
from django.http.response import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.template.context_processors import request
from functools import wraps
from records.models import Appointment, Complaint, Injury, Medication, Surgery, Customer
from datetime import date, datetime
from decimal import Decimal
from phonenumber_field.phonenumber import PhoneNumber
from django.forms.models import model_to_dict

from records.forms import AppointmentForm

def make_json_safe(data):
    safe = {}
    for key, value in data.items():

        if isinstance(value, (date, datetime)):
            safe[key] = value.isoformat()

        elif isinstance(value, Decimal):
            safe[key] = float(value)

        elif isinstance(value, PhoneNumber):
            safe[key] = str(value)

        else:
            safe[key] = value

    return safe

def save_customer_data(request):
    customer_form = forms.CustomerForm(request.session.get('step_1_data'))
    address_form  = forms.AddressForm(request.session.get('step_2_data'))
    hr_form       = forms.HRForm(request.session.get('step_3_data'))

    med_data      = request.session.get('step_4_data', [])
    surg_data     = request.session.get('step_5_data', [])
    inj_data      = request.session.get('step_6_data', [])
    comp_data     = request.session.get('step_7_data', [])
    
    if not customer_form.is_valid() and address_form.is_valid() and hr_form.is_valid() :
        return HttpResponse("Unexpected error: unconsistant data")
    
    customer = customer_form.save()
    
    address = address_form.save(commit = False)
    address.customer = customer
    address.save()
    
    hr = hr_form.save(commit = False)
    hr.customer = customer
    hr.save()
    
    
    for item in med_data:
        if item and item.get('name'):
            Medication.objects.create(customer=customer, **item)
    
    
    for item in surg_data:
        if item and item.get('name'):
            Surgery.objects.create(customer=customer, **item)
    
    
    for item in inj_data:
        if item and item.get('type'):
            Injury.objects.create(customer=customer, **item)
    

    for item in comp_data:
        if item and item.get('title'):
            Complaint.objects.create(customer=customer, **item)
    
    request.session.flush()
    
    return True

def create_appointment(request):
    form = forms.AppointmentForm(request.POST)
    
    if form.is_valid():
        appointment = form.save()
        return JsonResponse({
            "success": True,
            "message": "Created",
            "item":model_to_dict(appointment),
            "mode": "created"
        }, status = 201)
            
    return JsonResponse({
        "success": False,
        "error": form.errors,
        "message": "Invalid Form",
    }, status = 400)

def update_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, pk=appointment_id)
    form = AppointmentForm(request.POST, instance=appointment)

    if form.is_valid():
        appointment = form.save()

        return JsonResponse({
            "success": True,
            "message": "Appointment updated",
            "item":model_to_dict(appointment),
            "mode": "updated"
        }, status = 200)

    return JsonResponse({
        "success":False,
        "error": form.errors,
        "message": "Invalid Form"
    }, status=400)