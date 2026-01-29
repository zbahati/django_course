from django.shortcuts import render
# Create your views here.

def home(request):
  skills = ["Python", "Django", "Flask"]
  
  return render(request, 'core/home.html',{'skills': skills})

def about(request):
  return render(request, 'core/about.html')

def contact(request):
  infos = ["Bahati", 20, "Rubavu", 'Gisenyi', "ITUZE"]
  
  return render(request, 'core/contact.html', {'infos': infos})