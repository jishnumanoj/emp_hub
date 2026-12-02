from django.shortcuts import render

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import authentication,permissions

from employee_management.serializers import EmployeeSerializer

from employee_management.models import Employee

# Create your views here.

class EmployeeListCreateView(CreateAPIView,ListAPIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]
    
    serializer_class = EmployeeSerializer
    
    queryset = Employee.objects.all()   
    
class EmployeeRetrieveUpdateDestroyView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAdminUser]
    
    serializer_class = EmployeeSerializer
    
    queryset = Employee.objects.all()
    