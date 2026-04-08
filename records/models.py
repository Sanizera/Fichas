from django.db import models
from localflavor.br.models import BRStateField, BRCPFField, BRPostalCodeField
from phonenumber_field.modelfields import PhoneNumberField # type: ignore
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import timedelta

# Create your models here.
class Customer(models.Model):
 
    name = models.CharField(max_length=16)
    surname = models.CharField(max_length=32)
    cpf = models.IntegerField(max_length= 14, unique= True)#BRCPFField(unique=True)
    birthday = models.DateField()
    profession = models.CharField(max_length=32)
    occupation = models.CharField(max_length=32)
    indication_fk = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="indications" 
    )
    indication_name = models.CharField(max_length=32, null=True, blank=True)
    religion = models.CharField(max_length = 32, null=True, blank=True)
    phone_number = PhoneNumberField(region= 'BR')
    email = models.EmailField(unique=True)
    register_date = models.DateField(auto_now_add=True, blank=True, null=True)
    def indication(self):
        return self.indication_fk if self.indication_fk else self.indication_name
    
    @property
    def full_name(self):
        return f'{self.name} {self.surname}'
    
    def __str__(self):
        return f'{self.name} {self.surname}'

class Address(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='address')
    cep = BRPostalCodeField()
    state = BRStateField()
    city = models.CharField(max_length=64)
    district = models.CharField(max_length=64, blank=True, null=True)
    street = models.CharField(max_length=64, blank=True, null=True)
    number = models.CharField(max_length=10, blank = True, null = True)
    complement = models.CharField(max_length=32, blank=True, null=True)
    
    def __str__(self):
        return f'{self.customer}: {self.city} street {self.street} number {self.number}'

class Medication(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='medications')
    name = models.CharField(max_length=128) 
    duration = models.CharField(max_length=64)
    notes = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f'{self.name}'
   
class Surgery(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='surgeries')
    name = models.CharField(max_length=128)
    duration = models.CharField(max_length=64)
    notes = models.TextField(blank=True, null=True)   
    
    def __str__(self):
        return f'{self.name}'

class Injury(models.Model):
    INJURY_TYPES = [
        ('CRANIAL', 'Cranial injury'),
        ('SPINAL', 'Spinal injury'),
        ('CORONARY', 'Coronary injury')
    ]
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="injuries")
    type = models.CharField(max_length=16, choices=INJURY_TYPES)
    duration = models.CharField(max_length=64)
    details = models.TextField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    def __str__(self):
        return f'{self.get_type_display()}'

class HealthRecord(models.Model):
    PRESSURE_CHOICES = [
        ('HIGH', 'High'),
        ('NORMAL', 'Normal'),
        ('LOW', 'Low')
    ]
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name="health_record")
    blood_pressure = models.CharField(max_length=10, choices=PRESSURE_CHOICES, default='NORMAL')
    diabetes = models.BooleanField(default=False)
    diabetes_duration = models.CharField(max_length=16, blank=True, null=False)
    notes = models.TextField(blank = True, null=True)
    
    def __str__(self):
        return f'Health record of {self.customer}'

class Complaint(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="complaints")
    title = models.CharField(max_length=128)
    description = models.TextField(blank=True, null=True)
    intensity = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(10)], blank=True, null=True)
    started_at = models.CharField(max_length=64)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.title} ({self.customer})'
    
class Appointment(models.Model):
    STATUS_CHOICES = [
        ('marked', 'marked'),
        ('confirmed', 'confirmed'),
        ('remarked', 'remarked'),
        ('cancelled', 'cancelled'),
        ('completed', 'completed')
    ]   
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="appointments")
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    service = models.CharField(max_length=50)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='0')
    notes = models.TextField(max_length=256, blank=True, null=True)


    def __str__(self):
        return f'{self.date} {self.start_time}: {self.customer}'

