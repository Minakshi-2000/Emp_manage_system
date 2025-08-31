from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'position', 'salary', 'contact', 'created_at')
    list_filter = ('department', 'position', 'created_at')
    search_fields = ('name', 'department', 'position')
    list_per_page = 20
    ordering = ('name',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'contact')
        }),
        ('Employment Details', {
            'fields': ('department', 'position', 'salary')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at')
