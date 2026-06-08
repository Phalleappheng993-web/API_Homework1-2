from django.contrib import admin

# Register your models here. user:Homework1 pw:HW123123
from django.contrib import admin
from .models import Item

admin.site.register(Item)