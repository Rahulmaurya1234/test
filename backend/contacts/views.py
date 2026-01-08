from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Contact
import json

@csrf_exempt
def contacts_api(request):
    # READ
    if request.method == "GET":
        data = list(Contact.objects.values())
        return JsonResponse(data, safe=False)

    # CREATE
    if request.method == "POST":
        body = json.loads(request.body)
        Contact.objects.create(
            name=body["name"],
            email=body["email"],
            phone=body["phone"]
        )
        return JsonResponse({"message": "Contact added"})
@csrf_exempt
def contact_detail_api(request, id):
    try:
        contact = Contact.objects.get(id=id)
    except Contact.DoesNotExist:
        return JsonResponse({"error": "Not found"}, status=404)

    # UPDATE
    if request.method == "PUT":
        body = json.loads(request.body)
        contact.name = body["name"]
        contact.email = body["email"]
        contact.phone = body["phone"]
        contact.save()
        return JsonResponse({"message": "Contact updated"})

    # DELETE
    if request.method == "DELETE":
        contact.delete()
        return JsonResponse({"message": "Contact deleted"})
