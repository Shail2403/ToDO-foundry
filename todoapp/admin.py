from django.contrib import admin

from todoapp.models import Task

class TaskAdmin(admin.ModelAdmin):
    list_display=('task_overview','is_completed','created_at','updated_at')
    
    def task_overview(self,obj):
        if len(obj.task)>25:
            return f"{obj.task[:25]}..."
        return obj.task
    
    #column name change
    task_overview.short_description='Task'

# Register your models here.
admin.site.register(Task,TaskAdmin)