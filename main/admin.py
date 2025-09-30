# main/admin.py
from django.contrib import admin
from .models import Department, Program, Lecturer, HomePageContent

admin.site.register(Department)
admin.site.register(Program)
admin.site.register(Lecturer)
admin.site.register(HomePageContent)