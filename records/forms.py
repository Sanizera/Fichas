from . import models 
from django import forms
from django.forms import HiddenInput, ModelForm, ValidationError

class QueryForm(forms.Form):
    qcustomer = forms.CharField(label="Customer")
    qdate = forms.DateField(label="Date")
    qservice = forms.CharField(label="Service")

class CustomerForm(ModelForm):
    class Meta:
        model = models.Customer
        fields = "__all__"
        error_messages = {
            "name": {"required": "Inform a name"}
        }

class AppointmentForm(ModelForm):

    start_time = forms.TimeField(
        widget=forms.TimeInput(attrs={"type": "time"}),
        input_formats=["%H:%M"]
    )

    end_time = forms.TimeField(
        widget=forms.TimeInput(attrs={"type": "time"}),
        input_formats=["%H:%M"]
    )

    date = forms.DateField(
        widget=forms.DateInput(attrs={"type":"date"}),
        input_formats=["%Y-%m-%d"]
    )
    
    class Meta:
        model = models.Appointment
        fields = [
            "customer",
            "date",
            "start_time",
            "end_time",
            "service",
            "status",
            "notes",
        ]

    def clean(self):
        self.cleaned_data = super().clean()

        self.start_time = self.cleaned_data.get("start_time")        
        self.end_time = self.cleaned_data.get("end_time")

        if self.start_time and self.end_time and self.start_time >= self.end_time:
            raise forms.ValidationError("end time must be later than start time.")

        return self.cleaned_data

            
class AddressForm(ModelForm):
    class Meta:
        model = models.Address
        fields = [
            'cep',
            'state',
            'city',
            'district',
            'street',
            'number',
            'complement'
        ]

class MedicationForm(ModelForm):
    class Meta:
        model = models.Medication
        fields = [
            'customer',
            'name',
            'duration',
            'notes'
        ]
        widgets = {
            'customer': HiddenInput()
        }
    
class SurgeryForm(ModelForm):
    class Meta:
        model = models.Surgery
        fields = [
            'customer',
            'name',
            'duration',
            'notes'
        ]
        widgets = {
            'customer': HiddenInput()
        }

class InjuryForm(ModelForm):
    class Meta:
        model = models.Injury
        fields = [
            'customer',
            'type',
            'duration',
            'details',
            'notes'
        ]
        widgets = {
            'customer': HiddenInput()
        }

class HRForm(ModelForm):
    class Meta:
        model = models.HealthRecord
        fields = [
            
            'blood_pressure',
            'diabetes',
            'diabetes_duration',
            'notes'
        ]
    
class ComplaintForm(ModelForm):

    class Meta:
        model = models.Complaint
        fields = [
            'customer',
            'title',
            'description',
            'intensity',
            'started_at',
            'notes'
        ]
        widgets = {
            'customer': HiddenInput()
        }
        
