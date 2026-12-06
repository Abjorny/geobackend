from django.contrib import admin
from .models import User, Report

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'created_at']

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['user', 'point_id', 'status', 'created_at']
    list_filter = ['status']
    actions = ['approve', 'reject']

    def approve(self, request, queryset):
        queryset.update(status='approved')
    approve.short_description = "Одобрить"

    def reject(self, request, queryset):
        queryset.update(status='rejected')
    reject.short_description = "Отклонить"