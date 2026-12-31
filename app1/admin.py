from django.contrib import admin
# from app1.models import Task
from .models import Task
class show(admin.ModelAdmin):
    list_display=('task','is_completed','updated_at')


# Register your models here.
admin.site.register(Task,show)