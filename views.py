from django.shortcuts import render
from app1.models import Profile
# Create your views here.
def task1(request):
    all_student = Profile.objects.all()
    print(all_student)
    return render(request,'app1/profile.html',{'students':all_student})