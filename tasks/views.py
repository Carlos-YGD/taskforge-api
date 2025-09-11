from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view([“GET”])
def health(request):
return Response({“status”: “ok”})

config/urls.py

 
from django.contrib import admin
from django.urls import path
from tasks.views import health

urlpatterns = [
path(“admin/”, admin.site.urls),
path(“api/health/”, health),
]
# Create your views here.