from django.shortcuts import render
# Create your views here.

def home(request):
  skills = ["Python", "Django", "Flask"]
  title = "Django PROJECT"
  return render(request, 'core/home.html',{'skills': skills, 'head_title': title})

def about(request):
  return render(request, 'core/about.html')

def contact(request):
  return render(request, 'core/contact.html')