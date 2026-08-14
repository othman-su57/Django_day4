import re
from django.shortcuts import render

# Create your views here.
def courseIndex (request):
    return render (request , 'course/index.html' , context = {"course_name" : "django" , "course_id" : 1 , "quantity" : 0 })



def courses (request):
    list_of_courses = ["django" , "falsk" , "python" , "html" , "css"]
    return render (request , 'course/courses.html' ,{"list_of_courses" : list_of_courses} )