from django.contrib import admin
from . import models
# Register your models here.

admin.site.register(models.Customer)
admin.site.register(models.Address)
admin.site.register(models.HealthRecord)
admin.site.register(models.Medication)
admin.site.register(models.Surgery)
admin.site.register(models.Injury)
admin.site.register(models.Complaint)
admin.site.register(models.Appointment)