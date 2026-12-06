from rest_framework import serializers
from .models import User, Report

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id']

class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = ['id', 'point_id', 'photo', 'status', 'created_at']
        read_only_fields = ['status', 'created_at']