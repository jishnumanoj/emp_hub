from django.shortcuts import render

from rest_framework.generics import CreateAPIView

from accounts.serializers import AdminSerialaizer
# Create your views here.


class AdminCreateView(CreateAPIView):
    
    serializer_class = AdminSerialaizer
    
    