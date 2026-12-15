from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from products.models import Category
from enquiries.models import Enquiry

def home(request):
    categories = Category.objects.filter(is_active=True).order_by("sort_order", "name")
    return render(request, "core/index.html", {"categories": categories})

def services(request):
    return render(request, "core/services.html")

def about(request):
    return render(request, "core/about.html")

def contact(request):
    if request.method == "POST":
        required_fields = ["name", "email", "category", "message"]
        missing = [field for field in required_fields if not request.POST.get(field, "").strip()]
        if missing:
            error_message = "Please complete all required fields."
            if request.headers.get("x-requested-with") == "XMLHttpRequest":
                return JsonResponse({"ok": False, "message": error_message}, status=400)
            messages.error(request, error_message)
            return redirect("contact")

        Enquiry.objects.create(
            name=request.POST.get("name", "").strip(),
            email=request.POST.get("email", "").strip(),
            company=request.POST.get("company", "").strip(),
            country=request.POST.get("country", "").strip(),
            category=request.POST.get("category", "").strip(),
            quantity=request.POST.get("quantity", "").strip(),
            brands=request.POST.get("brands", "").strip(),
            message=request.POST.get("message", "").strip(),
        )
        success_message = "Thank you! Your enquiry has been submitted. Our team will contact you."
        if request.headers.get("x-requested-with") == "XMLHttpRequest":
            return JsonResponse({"ok": True, "message": success_message})
        messages.success(request, success_message)
        return redirect("contact")

    return render(request, "core/contact.html")
