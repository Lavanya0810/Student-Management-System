from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id','name','age','email','gender','date_of_birth','course']

    def validate_age(self,value):
        if value<18:
            return serializers.ValidationError("age must be gt 18")
        return value