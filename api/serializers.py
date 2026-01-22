from rest_framework import serializers
from api.models import company,employee


class companySerializer(serializers.HyperlinkedModelSerializer):
    company_id = serializers.ReadOnlyField()
    class Meta:
        model = company
        fields = "__all__"

class employeeSerializer(serializers.HyperlinkedModelSerializer):
    id = serializers.ReadOnlyField()
    class Meta:
        model = employee
        fields = "__all__"        