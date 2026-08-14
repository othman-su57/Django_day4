from django import forms
class StudentForm (forms.Form):
    name = forms.CharField(max_length=20 , required=True )
    age = forms.IntegerField(max_value=100 , required=True)
    img = forms.ImageField(max_length=100 , required=True )


from .models import Student
class StudentModelForm (forms.ModelForm):
    class Meta :
        model = Student
        fields = "__all__"
    def clean(self):
        return super().clean()