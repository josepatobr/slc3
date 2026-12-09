from django.contrib import admin
from django.urls import path, include

urlpatterns = [
        path("admin/", admin.site.urls), 
        path("slc3/", include("home.urls")),
        path("cadastro/", include("cadastro.urls"))

    ]
