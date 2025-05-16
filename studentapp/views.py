from django.shortcuts import render,redirect
from .models import students
from .forms import StudentForm

def home(request):
    return render(request,'home.html')

def addstudentform(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            students=form.save()
            return render(request,'home.html',
            {
                'rollno':students.rollno,
                'name':students.name,
                'email':students.email,
                'phonenumber':students.phonenumber,
                'address':students.address
                # 'image':students.image
            })
    else:
        form=StudentForm()
    return render (request,'form.html',{'form': form})

def displaystudentform(request):
    display_students=students.objects.all()
    return render (request,'display.html',{'display_students': display_students})
    

def deletestudent(request,rollno):
    std=students.objects.get(rollno=rollno)
    std.delete()
    return redirect ('displaystudentform')

def editstudent(request,rollno):
    student=students.objects.get(rollno=rollno)
    if request.method=='POST':
        student.name=request.POST['name']
        student.email=request.POST['email']
        student.phonenumber=request.POST['phonenumber']
        student.address=request.POST['address']
        # student.image=request.POST['image']
        student.save()
        return redirect('displaystudentform')
    
    return render (request,'edit.html',{'student': student})