#import imp
from django.urls import path
from .views import courseIndex , courses
#127.0.0.1:8000/courses
urlpatterns = [
  path("" , courses),
  path ( 'index' , courseIndex) , 
]
