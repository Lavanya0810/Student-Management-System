from django.contrib import admin
from .models import Student,StudentProfile,Subject,Department

# Register your models here.
# admin.site.register(Student)
@admin.register(Student)

class StudentAdmin(admin.ModelAdmin):
    list_display = ["id","name","age","email","gender","course"]

    search_fields = ["name","email"]

    list_filter = ["gender","course"]

    ordering = ["name"]

    list_per_page = 10

admin.site.register(StudentProfile)
admin.site.register(Subject)
admin.site.register(Department)
