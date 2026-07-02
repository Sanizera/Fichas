from django.shortcuts import render, redirect, get_object_or_404
from .forms import RegisterForm
from django.contrib.messages import success
from django.http.response import JsonResponse
from django.contrib.auth.decorators import login_required
import json
from django.core.exceptions import PermissionDenied
from .models import User
# Create your views here.
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        
        if form.is_valid():
            user = form.save(commit=False)
            user.is_approved = False
            user.save()
            success(request, "Request submitted. Please wait approval")
            return redirect("accounts:login")
            
    else: 
        form = RegisterForm()
    
    return render(request, 'accounts/register.html', {'form':form})


@login_required
def edit_user(request, id):
    if not request.user.is_staff:
        raise PermissionDenied()
    if request.method != "PUT":
        return JsonResponse({"error":"only PUT allowed"}, status = 400)
    
    user = get_object_or_404(User, id = id)
    
    data = json.loads(request.body)

    user.is_approved = data.get("is_approved")
    user.is_staff = data.get("is_staff")

    user.save()
     
    

    return JsonResponse({
        "message": "changes applied",
        "is_approved": user.is_approved,
        "is_staff":user.is_staff
        }, 
        status = 200
        )
