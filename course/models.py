from django.db import models

# Create your models here.



class Course (models.Model):

    tracks = [("Open Source" , "Open Source"), ("AI", "AI") , ("Cross Platform" , "Cross Platform")]
    # tracks = Track.objects.all()
    # trackChoices = []
    # for track in tracks:
    #     trackChoices.append((track.name , track.name))
 
    code = models.CharField(max_length=30,primary_key=True , unique=True , null = False , verbose_name="Course_code" , db_column="Course_code")
    name = models.CharField(max_length=30  , null = True , blank = True)
    img = models.ImageField (upload_to= 'media/courses/' , null = True)
    track = models.CharField(max_length=20 ,choices= tracks , default= "Open Sources" )
    desc = models.TextField(max_length=200 , default="course description" )
    price = models.DecimalField(max_digits=5 , decimal_places=2 , default = 99.99)
    active = models.BooleanField (default="False")
    def __str__(self):
        return self.code

class Track(models.Model):
    name = models.CharField(max_length=30)
    def __str__(self):
        return self.name
    courses = models.ManyToManyField(Course , related_name="track_courses" , null = True)


from student.models import Student
class PrivateCourse (models.Model):
    course_name = models.CharField (max_length=20)
    Instructor_name = models.CharField(max_length=20)
    student_in_private_course = models.OneToOneField(Student, on_delete=models.CASCADE) 
    def __str__(self):
        return f"Instructor : {self.Instructor_name} , Student : {self.student_in_private_course}"