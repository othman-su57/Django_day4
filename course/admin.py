from django.contrib import admin

# Register your models here. 
from .models import Course , Track , PrivateCourse
admin.site.register(Course)
admin.site.register(Track)
admin.site.register(PrivateCourse)
