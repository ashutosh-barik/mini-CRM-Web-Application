from django.contrib import admin

# Register your models here.
from .models import Student, Staff

admin.site.register(Student)
admin.site.register(Staff)
