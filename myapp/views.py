from django.shortcuts import get_object_or_404, render, redirect
from myapp.models import Students

from myapp.forms import StudentForm



# Create your views here.
# ---------------------HOME VIEW---------------------
def home(request):
    return render(request, 'myapp/home.html')

# ---------------------ABOUT VIEW---------------------
def about(request):
    return render(request, 'myapp/about.html')

# ---------------------CONTACT VIEW----------------------------------
def contact(request):
    return render(request, 'myapp/contact.html')


# ---------------------REGISTER VIEW--------------------------------------------
def register(request):
    form = StudentForm()
    if request.method =='POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save(commit=True)
            form = StudentForm()
            return redirect('students')

    return render(request, 'myapp/register.html', {'form': form})


# ---------------------LOGIN VIEW------------------------------------------
def login(request): 
    return render(request, 'myapp/login.html')


# ---------------------STUDENTS VIEW---------------------------------------
def students(request):
    studentslist=Students.objects.all()
    return render(request, 'myapp/students.html', {'studentslist': studentslist})


# ---------------------EDIT VIEW----------------------------------------
def edit(request, id):
    student = Students.objects.get(sid=id)

    if request.method == "POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.address = request.POST['address']
        student.email = request.POST['email']
        student.phone = request.POST['phone']
        student.course = request.POST['course']
        student.save()
        return redirect('students')

    return render(request, 'myapp/edit.html', {'student': student})


# ---------------------VIEW VIEW-----------------------------------------
def view(request,id):
    std = get_object_or_404(Students,sid=id)
    return render(request,'myapp/show.html',{'std':std })


# ---------------------DELETE VIEW--------------------------------------------
def delete(request, id):
    student = get_object_or_404(Students, sid=id)

    if request.method == "POST":
        student.delete()
        return redirect('students')

    return render(request, 'myapp/delete.html', {'student': student})