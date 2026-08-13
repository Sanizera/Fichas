from django.shortcuts import render, redirect, get_object_or_404
from django.http.response import JsonResponse, HttpResponse, HttpResponseRedirect
from . import forms
from .util import save_customer_data, make_json_safe
from .models import Customer, Address, Medication, Surgery, Injury, HealthRecord, Complaint, Appointment
from accounts.models import User
from . import models
import json
from django.db.models import Q, Value
from django.db.models.functions import Concat
from django.urls import reverse 
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .util import create_appointment, update_appointment

from records.forms import AppointmentForm
# Create your views here.
@login_required
def index(request):
    return render(request, 'records/index.html')
    
@login_required
def new_customer(request):
    if request.method == 'POST':
        customer_form = forms.CustomerForm(request.POST, prefix = 'c')
        address_form  = forms.AddressForm(request.POST, prefix = 'a')
        hr_form       = forms.HRForm(request.POST, prefix='h')
        if customer_form.is_valid() and address_form.is_valid() and hr_form.is_valid():
            customer = customer_form.save()
            
            address = address_form.save(commit=False)
            address.customer = customer
            address.save()
            
            health_record = hr_form.save(commit=False)
            health_record.customer = customer
            health_record.save()
            
            return redirect(f'customer/{customer.id}/')
    else:
        customer_form = forms.CustomerForm(prefix = 'c')
        address_form  = forms.AddressForm(prefix = 'a')
        hr_form       = forms.HRForm(prefix='h')
    return render(request, "records/new_customer.html",{
        'customer_form': customer_form,
        'address_form': address_form, 
        'hr_form': hr_form
    })

@login_required
def edit_record(request, id):
    customer = get_object_or_404(Customer, id = id)
    if request.method == 'POST':
        customer_form = forms.CustomerForm(request.POST ,prefix='c', instance=customer)
        address_form = forms.AddressForm(request.POST ,prefix='a', instance=customer.address)
        hr_form = forms.HRForm(request.POST, prefix='h', instance = customer.health_record)
        if customer_form.is_valid() and address_form.is_valid() and hr_form.is_valid():
            try:
                customer_form.save()
                address_form.save() 
                hr_form.save()
                return redirect('records:customer', id= customer.id)
            except Exception as e: 
                return HttpResponse(f"Error: {e}")
    else:
        customer_form = forms.CustomerForm(prefix = 'c', instance=customer)
        address_form = forms.AddressForm(prefix='a', instance=customer.address)
        hr_form = forms.HRForm(prefix='h', instance = customer.health_record)
    return render(request, f'records/edit_record.html', {
        'customer':customer,
        'customer_form': customer_form,
        'address_form': address_form, 
        'hr_form': hr_form
    })
    
@login_required
def customer(request, id):
    customer = get_object_or_404(Customer, id = id)
    forms_list = {
        'med_form': forms.MedicationForm(initial={'customer': customer.id}),
        'surg_form': forms.SurgeryForm(initial={'customer': customer.id}),
        'inj_form': forms.InjuryForm(initial={'customer': customer.id}),
        'comp_form': forms.ComplaintForm(initial={'customer': customer.id})
    }
    infos = {
        'medications' : customer.medications.all(),
        'surgeries' : customer.surgeries.all(),
        'injuries' : customer.injuries.all(),
        'complaints' : customer.complaints.all()
    }
    return render(request, "records/customer.html",{
        'customer': customer,
        'forms': forms_list,
        'infos': infos
    })

@login_required 
def add_item(request, id):
    if request.method != 'POST':
        return JsonResponse(
            {
                "error": "Method Not Allowed",
                "message": "Only Post Allowed"
            },
            status = 405
        )
    try: 
        data = json.loads(request.body)
    except: 
        return JsonResponse(
                {
                    "error": "Bad Request",
                    "message": "Invalid JSON"
                },
                status=400
            )
    
    item_type = data.get("fieldtype")
    
    item_id = data.get("id")
    customer = get_object_or_404(Customer, id =id)
    
    data["customer"] = str(customer.id)
    
    form_map = {
        "medication": (forms.MedicationForm, models.Medication),
        "surgery": (forms.SurgeryForm, models.Surgery),
        "injury": (forms.InjuryForm, models.Injury),
        "complaint": (forms.ComplaintForm, models.Complaint),
        "appointment": (forms.AppointmentForm, models.Appointment)
    }
    if item_type not in form_map:
        return JsonResponse(
            {
                "error": "Bad Request",
                "message": "Invalid item_type"
            },
            status=400)
    FormClass, ModelClass = form_map[item_type]
    
    instance = None
    if item_id:
        instance = get_object_or_404(ModelClass, id = item_id, customer = customer)
    
    form = FormClass (data, instance= instance)
    
    if form.is_valid():
        item = form.save()
        return JsonResponse({
            "success": True,
            "item_id": item.id,
            "message": f"{item_type.capitalize()} added successfully",
            "mode": "updated" if item_id else "created",
            "item": {
                "customer":customer.id,
                "customer_name": f'{customer.name} {customer.surname}',
                "id": item.id,
                "type": item_type,
                
                "name": getattr(item, "name", None),
                "duration": getattr(item, "duration", None),
                "notes": getattr(item, "notes", None),
                
                "injtype": getattr(item, "type", None),
                "details": getattr(item, "details", None),
                
                "title": getattr(item, "title", None),
                "description": getattr(item, "description", None),
                "intensity": getattr(item, "intensity", None),
                "started_at": getattr(item, "started_at", None),
                "created_at": item.created_at.strftime("%Y-%m-%d") if hasattr(item, "created_at") else None,

                "date": item.date.strftime("%Y-%m-%d") if hasattr(item, "date") else None,
                "start_time": item.start_time.strftime("%H:%M") if hasattr(item, "start_time") else None,
                "end_time": item.end_time.strftime("%H:%M") if hasattr(item, "end_time") else None,
                "service": getattr(item, "service", None),
                "status": getattr(item, "status", None),
            }
        },status = 200)
        
    return JsonResponse({"success": False, "errors": form.errors}, status = 400)

@login_required
def customers(request):
    query = request.GET.get("q")

    if query:
        customers = Customer.objects.filter(Q(name__icontains = query) | Q(cpf__icontains = query))
    else:
        query = ""
        customers = Customer.objects.order_by("-id")[:10]

    return render(request, "records/customers.html",{
        "customers": customers,
        "query": query
    })    

@login_required
def delete_item(request, itemtype, id):
    if request.method != "DELETE":
        return JsonResponse(
            {
                "error":"Method Not Allowed",
                "message": "Only DELETE method allowed",
                "success": False
            }, status = 405
        )
    match(itemtype):
        case "med":
            item = Medication
        case "inj":
            item = Injury
        case "surg":
            item = Surgery
        case "comp":
            item = Complaint
        case "customer":
            item = Customer
        case "appointment":
            item = Appointment 
        case _:
            return JsonResponse({
                    "error": "Bad Request",
                    "message": "Invalid item Type",
                    "success": False
                    }, 
                status = 400
                )
 
    item = get_object_or_404(item, id= id)
    item.delete()
    return JsonResponse({
        "success": True,
        "message": "item deleted"
        },
    status = 200
    )

@login_required
def appointments(request, id=None ):
    form = forms.AppointmentForm()
    customer = request.GET.get("qcustomer")
    date = request.GET.get("qdate")
    service = request.GET.get("qservice")
    appointments = Appointment.objects.none()
    matched_customer = None

    if customer or date or service:
        appointments = Appointment.objects.all()
        if customer:

            appointments = appointments.annotate(
                full_name_db = Concat(
                    "customer__name",
                    Value(" "),
                    "customer__surname"
                )
            ).filter(   
                Q(full_name_db__icontains = customer)
                )
            
            exact_match = Customer.objects.annotate(
                full_name_db = Concat(
                    "name",
                    Value(" "),
                    "surname"
                )
            ).filter(full_name_db__iexact = customer)

            exact_match = list(exact_match[:2])

            if len(exact_match) == 1:
                matched_customer = exact_match[0]
        if date:
            appointments = appointments.filter(date = date)
        if service:
            appointments = appointments.filter(service__icontains = service)

        if matched_customer:
            form = forms.AppointmentForm(initial={
                "customer": matched_customer
            })
        
    
    context = {
        'form':form,
        'customer': matched_customer,
        'appointments':appointments
    }
    return render(request, "records/appointments.html", context)

def test(request, appointment):
    appointment = get_object_or_404(Appointment, id = appointment)
    return HttpResponse(appointment.start_time)     



def manage_users(request):
    if not request.user.is_staff:
        raise PermissionDenied()
    active_users = User.objects.filter(is_approved = True)
    pending_users = User.objects.filter(is_approved = False)
    return render(request, 'records/users.html',{
        "active_users":active_users,
        "pending_users":pending_users
    })

@login_required
def new_appointment(request, id):
    if request.method != 'POST':
        return JsonResponse({"error": "Bad Request", "message":"Only POST allowed"}, status=400)

    appointment_id = request.POST.get("id")

    if appointment_id:
        return update_appointment(request, appointment_id)
    else:
        return create_appointment(request)


    
 