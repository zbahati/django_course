from django.shortcuts import render, redirect, get_object_or_404
from .models import Skill, LanguangeSpeak
from .forms import SkillForm, LanguangeSpeakForm

from django.contrib.auth.decorators import login_required
# Create your views here.

def home(request):
  skills = Skill.objects.all()
  languagespeaks = LanguangeSpeak.objects.all()
  return render(request, 'core/home.html',{'skills': skills,'languagespeaks': languagespeaks})

def about(request):
  return render(request, 'core/about.html')

def contact(request):
  return render(request, 'core/contact.html')

@login_required
def add_skill(request):
  if request.method == 'POST':
    form = SkillForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect('/')
  else:
      form = SkillForm()
      
  return render(request, 'core/add_skills.html', {'form':form})

@login_required
def add_languange(request):
  if request.method == 'POST':
    form = LanguangeSpeakForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect('/')
  else:
      form= LanguangeSpeakForm()
  
  return render(request, 'core/add_language.html', {'form':form})

@login_required
def edit_skill(request, id):
  skill = get_object_or_404(Skill, id=id)
  
  if request.method == 'POST':
    form = SkillForm(request.POST, instance=skill)
    if form.is_valid():
      form.save()
      return redirect('/')
  else:
    form = SkillForm(instance=skill)
  
  return render(request, 'core/add_skills.html', {'form': form})

@login_required
def edit_language(request, id):
  language = get_object_or_404(LanguangeSpeak, id=id)
  
  if request.method == "POST":
    form = LanguangeSpeakForm(request.POST, instance=language)
    
    if form.is_valid():
      form.save()
      return redirect('/')
  else:
    form = LanguangeSpeakForm(instance=language)
  
  return render(request, 'core/add_language.html', {'form':form})

@login_required
def delete_language(request, id):
  language = get_object_or_404(LanguangeSpeak, id=id)
  language.delete()
  return redirect('/')

@login_required
def delete_skill(request, id):
  skill = get_object_or_404(Skill, id=id)
  skill.delete()
  return redirect('/')