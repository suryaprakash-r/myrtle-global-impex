from django.contrib import admin
from .models import Enquiry

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "company", "country", "category", "created_at", "is_contacted")
    list_filter = ("category", "is_contacted", "created_at")
    list_editable = ("is_contacted",)
    search_fields = ("name", "email", "company", "country", "brands", "message")
    readonly_fields = ("created_at",)
