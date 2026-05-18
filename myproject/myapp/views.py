from django.shortcuts import render,redirect
from .models import Student

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def services(request):
    return render(request, 'services.html')

def table(request):
    return render(request, 'table.html')

def test(request):
    return render(request, 'test.html')

def food(request):
    return render(request, 'food.html')

def college(request):
    return render(request, 'college.html')

def tag(request):
    return render(request, 'tag.html')


def student_form(request):

    if request.method == "POST":

        name = request.POST.get('name')
        age = request.POST.get('age')
        dob = request.POST.get('dob')
        register_number = request.POST.get('register_number')
        email = request.POST.get('email')

        Student.objects.create(
            name=name,
            age=age,
            dob=dob,
            register_number=register_number,
            email=email
        )
    return render(request, 'form.html')


def Student_result(request):
    result=Student.objects.all()
    
    return render(request,'Student_result.html',{"result":result})

def Student_edit(request,id):

    edit=Student.objects.filter(id=id)

    if request.method == "POST":

        name = request.POST.get('name')
        age = request.POST.get('age')
        dob = request.POST.get('dob')
        register_number = request.POST.get('register_number')
        email = request.POST.get('email')

        Student.objects.filter(id=id).update(
            name=name,
            age=age,
            dob=dob,
            register_number=register_number,
            email=email
            )
    return render(request,'student_edit.html',{"edit":edit})

def Student_delete(request, id):
    delete = Student.objects.filter(id=id)
    delete.delete()
    return redirect("student_result")