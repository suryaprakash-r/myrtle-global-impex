from django.contrib import admin
from django.urls import path
from core import views as core_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", core_views.home, name="home"),
    path("services/", core_views.services, name="services"),
    path("about-us/", core_views.about, name="about"),
    path("contact/", core_views.contact, name="contact"),
]
