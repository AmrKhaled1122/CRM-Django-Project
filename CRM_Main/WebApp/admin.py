from django.contrib import admin
from .models import *

@admin.register(category)
class CategoryAdmin(admin.ModelAdmin):
    pass

@admin.register(record)
class RecordAdmin(admin.ModelAdmin):
    pass

