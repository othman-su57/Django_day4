import re
from django.shortcuts import render , redirect , get_object_or_404
from django.http import HttpResponse
from .models import Student
# Create your views here.
def getStudents (request):
    return HttpResponse("<h1>these are students from student app</h1> ")

def studentIndex (request):
    return render (request , 'student/index.html')

def students(request):
    students = [{"id":1 , "name":"ahmed" , "age" : 25} , {"id":2 , "name":"menna" , "age" : 23}]
    list_of_students = ["ahmed mohammed" , "mohammed sabir" , "othman ahmed" , "menna ahmed"]
    return render (request , 'student/students.html' , {"list_of_students" : students , "count" : 1009090 , "price":5000})

def studentDetailsWithName (request , name):
    return render (request , 'student/details.html' , {"name":name})

def studentDetailsWithId(request , id):
    return render (request , 'student/details.html' , {"id" : id})
def show_students_from_db(request):
    students = Student.objects.all()
    return render (request , 'student/studentsfromdb.html' , {"students":students})

def delete_with_id(request , id):
    obj = get_object_or_404(Student , pk = id)
    # student = Student.objects.get(id = id)
    obj.delete()
    return redirect('show_students_from_db')


def edit_with_id(request, id):
    # 1. Get the student from the database
    obj = get_object_or_404(Student, pk=id)

    if request.method == "POST":
        # 2. If the form was submitted, update the data
        obj.name = request.POST.get('name')
        obj.age = request.POST.get('age')

        # Only update the image if the user uploaded a new one
        if request.FILES.get('img'):
            obj.img = request.FILES.get('img')

        # 3. Save the changes to the database! (This was missing)
        obj.save()
        return redirect('show_students_from_db')

    # 4. If it's a GET request, show the edit form, passing the current student
    return render(request, 'student/edit.html', {"student": obj})
def add_student(request):
    if request.method == "POST":
       name =  request.POST.get('name')
       age = request.POST.get('age')
       img = request.FILES.get ('img')
       # validate date
       obj = Student (name = name , age = age , img = img)
       obj.save ()
    #    Student.objects.create (name = name , age = age , img = img)
       return redirect('show_students_from_db')
    elif request.method == "GET":
        return render (request , 'student/add.html' )
    
from .forms import StudentForm

def add_student_from_form(request):
    if request.method == "POST":
    #    obj = StudentForm(request.POST)
       name =  request.POST.get('name')
       age = request.POST.get('age')
       img = request.FILES.get ('img')
       # validate date
       obj = Student (name = name , age = age , img = img)
       obj.save ()
    #    Student.objects.create (name = name , age = age , img = img)
       return redirect('show_students_from_db')
    elif request.method == "GET":
        return render (request , 'student/add.html' , {"form" :StudentForm() } )
    

from .forms import StudentModelForm
def add_student_from_modelform(request):
    if request.method == "POST":
       obj = StudentModelForm(request.POST , request.FILES)
       if obj.is_valid():
        obj.save ()
    #    Student.objects.create (name = name , age = age , img = img)
       return redirect('show_students_from_db')
    elif request.method == "GET":
        return render (request , 'student/add.html' , {"form" :StudentModelForm() } )
    