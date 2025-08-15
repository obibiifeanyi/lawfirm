from django.urls import path
from . import views

urlpatterns = [
    path('contact/', views.contact_page, name='contact'),
    path('', views.contact_details, name='contact_details'),
]
