from django.urls import path
from .views import *
#127.0.0.1:8000/students
urlpatterns = [
  path ("" ,students , name = "students" ), 
  path ("add" ,add_student , name = "addstudent" ), 
  path ("addwithform" ,add_student_from_form , name = "add_student_from_form" ), 
  path ("addwithmodelform" ,add_student_from_modelform , name = "addwithmodelform" ), 
  path ("fromdb" ,show_students_from_db , name = "show_students_from_db" ), 
  path ('ahmed' , getStudents), 
  path('index' ,studentIndex , name = 'studentIndex' ) , 
  path("details/<int:id>" , studentDetailsWithId , name = 'student_with_id'),
  path("delete/<int:id>" , delete_with_id , name = 'delete_with_id'),
  path("edit/<int:id>" , edit_with_id , name = 'edit_with_id'),
  path ("details/<str:name>" , studentDetailsWithName),

]
