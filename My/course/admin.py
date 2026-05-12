from django.contrib import admin
from course.models import course

# Register your models here.
class courseAdmin(admin.ModelAdmin):
    list_display = ["Course_icon", "Course_title", "Course_desc", "Course_price", "Course_duration"]

admin.site.register(course, courseAdmin)    