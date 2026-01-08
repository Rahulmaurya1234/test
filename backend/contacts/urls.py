from django.urls import path
from .views import contacts_api, contact_detail_api

urlpatterns = [
    path("contacts/", contacts_api),
    path("contacts/<int:id>/", contact_detail_api),
]
