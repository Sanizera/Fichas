from django.urls import path
from . import views
app_name = "records"
urlpatterns = [
    path("", views.index, name="index"),
    path("new_customer", views.new_customer, name="new_customer"),
    path("customer/<int:id>/", views.customer, name="customer"),
    path("customer/<int:id>/add/", views.add_item, name="add_item"),
    path("customers", views.customers, name="customers"),
    path("edit_record/<int:id>/", views.edit_record, name="edit_record"),
    path("delete_item/<str:itemtype>/<int:id>/", views.delete_item, name="delete_item"),
    path("appointments/<int:id>/", views.appointments, name="customer_appointments" ),
    path("appointments", views.appointments, name="appointments"),  
    path("appointment/<int:appointment>", views.test, name="appointment"),
    path("customer/<int:id>/new_appointment", views.new_appointment, name="new_appointment"),
    path('manage_users', views.manage_users, name='manage_users')
]
    