from django.shortcuts import render
from rest_framework import viewsets
from api.models import company,employee
from api.serializers import companySerializer,employeeSerializer
from rest_framework .decorators import action
from rest_framework .response import Response

# Create your views here.
class companyViewSet(viewsets.ModelViewSet):
    queryset = company.objects.all()
    serializer_class = companySerializer

    @action(detail = True,methods=['get'])

    def employees(self,request,pk = None):
        comp = company.objects.get(pk=pk)
        emps = employee.objects.filter(company=comp)
        emps_serializer = employeeSerializer(emps,many=True,context={'request':request})
        return Response(emps_serializer.data)


class employeeViewSet(viewsets.ModelViewSet):
    queryset = employee.objects.all()
    serializer_class = employeeSerializer
