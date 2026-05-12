from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

def services(request):
    return render(request,'services.html')

def table(request):
    return render(request,'table.html')

def test(request):
    return render(request,'test.html')

def food(request):
    return render(request,'food.html')

def tag(request):
    return render(request,'tag.html')



